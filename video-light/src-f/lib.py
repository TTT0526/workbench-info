import bpy,sys,os,math,time,random
import numpy as np
from math import sin,cos,pi,radians
from mathutils import Vector,Matrix,Quaternion
HERE=os.path.dirname(os.path.abspath(__file__));FD=os.path.join(HERE,'fonts')
A=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
OUT=os.path.abspath(A[0]);REQ=set(int(x) for x in A[1].split('+')) if len(A)==4 else set(range(int(A[1]),int(A[2])));PCT,SMP=int(A[-2]),int(A[-1])
LIM=float(os.environ.get('LIM','1e9'));T0=time.time();FPS=30;SPB=FPS*60/128.
cl=lambda x,a=0.,b=1.:min(b,max(a,x));sm=lambda u:(lambda u:u*u*(3-2*u))(cl(u));eo=lambda u:1-(1-cl(u))**3
def back(u,c=1.4):u=cl(u);return 1+(c+1)*(u-1)**3+c*(u-1)**2
def nodf(u):return 0. if u<=0 or u>=1 else sin(pi*u**.55)**1.4
def hop(u):return 0. if u<=0 or u>=1 else 4*u*(1-u)
KK=lambda s:[s,s+1,s+2,s+2.75,s+3.5]
EASE={'sm':sm,'out':eo,'lin':cl,'in':lambda u:cl(u)**2,'back':back}
def track(keys):
    ks=[(t,Vector(v) if isinstance(v,(tuple,list)) else float(v),d,e) for t,v,d,e in keys]
    def f(b):
        v=ks[0][1]
        for t,val,d,e in ks[1:]:
            if b<=t:break
            u=EASE[e]((b-t)/d) if d>0 else 1.;v=v.lerp(val,u) if isinstance(v,Vector) else v+(val-v)*u
        return v
    return f
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True);bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR';_PQ.clear();_cap.clear();return bpy.context.scene
def setup(S,mblur=True,view='AgX - Medium High Contrast',bounces=None):
    S.render.engine='CYCLES';S.cycles.samples=SMP;S.cycles.use_denoising=True;S.render.resolution_x=1080;S.render.resolution_y=810;S.render.resolution_percentage=PCT;S.render.fps=FPS
    S.render.use_motion_blur=mblur;S.render.motion_blur_shutter=.5;S.render.use_persistent_data=True
    if os.environ.get('GPU'):
        try:
            p=bpy.context.preferences.addons['cycles'].preferences;p.compute_device_type=os.environ['GPU'];p.get_devices()
            for dv in p.devices:dv.use=dv.type!='CPU'
            S.cycles.device='GPU';S.cycles.denoising_use_gpu=True
        except Exception as e:print('gpu fail',e)
    else:S.render.threads_mode='FIXED';S.render.threads=4
    try:S.view_settings.view_transform='AgX';S.view_settings.look=view
    except Exception as e:print('look',e)
    S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=95
MARG=4
def render(S,g0,g1,pre=None,tag='x',mpre=MARG,mpost=MARG):
    d=os.path.join(OUT,tag);os.makedirs(d,exist_ok=True);n=0
    for g in sorted(REQ):
        if not g0-mpre<=g<g1+mpost:continue
        p=os.path.join(d,f'{g:04d}.jpg')
        if os.path.exists(p):continue
        if time.time()-T0>LIM:print('LIMIT at',tag,g,flush=True);return False
        if pre:pre(g)
        S.frame_set(g);S.render.filepath=p;bpy.ops.render.render(write_still=True);n+=1
    print('DONE',tag,g0,g1,n,round(time.time()-T0,1),flush=True);return True
def want(g0,g1,tag='x',mpre=MARG,mpost=MARG):return any(g0-mpre<=g<g1+mpost and not os.path.exists(os.path.join(OUT,tag,f'{g:04d}.jpg')) for g in REQ)
def fpath(tag,g):                                   # the frame of another scene, or the nearest one that exists (freeze)
    d=os.path.join(OUT,tag)
    for k in list(range(0,90))+[-i for i in range(1,60)]:
        p=os.path.join(d,f'{g-k:04d}.jpg')
        if os.path.exists(p):return p
    return None
def pipmat(emit=.6,rough=.55,window=False,coat=0.,back=None):   # a surface that shows another scene: as a print (UV) or as a window onto it (screen space)
    m=bpy.data.materials.new('pip');m.use_nodes=True;T=m.node_tree;P=T.nodes['Principled BSDF'];tx=T.nodes.new('ShaderNodeTexImage');tx.extension='EXTEND';P.inputs['Roughness'].default_value=rough
    if window:tc=T.nodes.new('ShaderNodeTexCoord');T.links.new(tc.outputs['Window'],tx.inputs['Vector'])
    if coat:P.inputs['Coat Weight'].default_value=coat;P.inputs['Coat Roughness'].default_value=.04
    src=tx.outputs['Color']
    if back is not None:
        ge=T.nodes.new('ShaderNodeNewGeometry');mx=T.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[7].default_value=(*back,1);T.links.new(ge.outputs['Backfacing'],mx.inputs[0]);T.links.new(tx.outputs['Color'],mx.inputs[6]);src=mx.outputs[2]
        em=T.nodes.new('ShaderNodeMath');em.operation='SUBTRACT';em.inputs[0].default_value=1.;T.links.new(ge.outputs['Backfacing'],em.inputs[1]);ml=T.nodes.new('ShaderNodeMath');ml.operation='MULTIPLY';ml.inputs[1].default_value=emit;T.links.new(em.outputs[0],ml.inputs[0]);T.links.new(ml.outputs[0],P.inputs['Emission Strength']);m['emul']=ml.name
    T.links.new(src,P.inputs['Base Color']);T.links.new(src,P.inputs['Emission Color'])
    if back is None:P.inputs['Emission Strength'].default_value=emit
    return m,tx
def pipemit(m,v):
    T=m.node_tree
    if 'emul' in m.keys():T.nodes[m['emul']].inputs[1].default_value=v
    else:T.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=v
def pipset(tx,tag,g):
    p=fpath(tag,g)
    if p is None:return
    old=tx.image;img=bpy.data.images.load(p,check_existing=True);tx.image=img
    if old is not None and old!=img and old.users==0:bpy.data.images.remove(old)
def quad(x0,y0,x1,y1,z=0.,uv=(0,0,1,1)):
    me=bpy.data.meshes.new('q');me.from_pydata([(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[],[(0,1,2,3)]);u=me.uv_layers.new(name='UVMap')
    for i,c in enumerate(((uv[0],uv[1]),(uv[2],uv[1]),(uv[2],uv[3]),(uv[0],uv[3]))):u.data[i].uv=c
    o=bpy.data.objects.new('q',me);bpy.context.scene.collection.objects.link(o);return o
def empty(loc=(0,0,0),parent=None):
    e=bpy.data.objects.new('e',None);bpy.context.scene.collection.objects.link(e);e.location=loc;e.parent=parent;return e
lerp=lambda a,b,u:Vector(a)+(Vector(b)-Vector(a))*u
# ---------- geometry
_cap={}
def fnt(n):return bpy.data.fonts.load(os.path.join(FD,n),check_existing=True)
def only(o):
    bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
def _curve(S,txt,fn,size,ext,bev,trk,res,bres,fill,offset):
    c=bpy.data.curves.new('t','FONT');c.body=txt;c.font=fnt(fn);c.size=size;c.space_character=trk;c.resolution_u=res;c.extrude=ext/2;c.bevel_depth=bev;c.bevel_resolution=bres;c.offset=offset
    if not fill:c.fill_mode='NONE'
    o=bpy.data.objects.new('t',c);bpy.context.scene.collection.objects.link(o);return o
def capH(fn):
    if fn not in _cap:
        o=_curve(None,'H',fn,1,0,0,1,4,0,True,0);bpy.context.view_layer.update();_cap[fn]=o.dimensions.y;bpy.data.objects.remove(o)
    return _cap[fn]
def text(txt,fn,cap=1.,ext=.1,bev=.01,trk=1.,res=12,bres=3,fill=True,offset=0.,to='MESH',width=None):
    size=cap/capH(fn);o=_curve(None,txt,fn,size,ext,bev,trk,res,bres,fill,offset)
    if width:bpy.context.view_layer.update();o.data.size=size*width/o.dimensions.x
    if to:only(o);bpy.ops.object.convert(target=to);o=bpy.context.object
    return o
def bbl(o):
    bpy.context.view_layer.update();v=[Vector(c) for c in o.bound_box];return [min(p[i] for p in v) for i in range(3)],[max(p[i] for p in v) for i in range(3)]
def place(o,anchor=(.5,0,0),at=(0,0,0)):                # put the bbox anchor at the object origin, then move the object
    lo,hi=bbl(o);o.data.transform(Matrix.Translation([-(lo[i]+(hi[i]-lo[i])*anchor[i]) for i in range(3)]));o.location=at;return o
def split(o,anchor=(.5,0,0)):                           # one object per glyph, left to right
    only(o);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.separate(type='LOOSE');bpy.ops.object.mode_set(mode='OBJECT')
    P=sorted(bpy.context.selected_objects,key=lambda q:(q.matrix_world@Vector(bbl(q)[0])).x);G=[]
    for p in P:
        lo,hi=bbl(p);x1=(p.matrix_world@Vector(hi)).x
        if G and x1<G[-1][1]+.02*abs(o.scale.x):G[-1][0].append(p)
        else:G.append([[p],x1])
    L=[]
    for g,_ in G:
        if len(g)>1:
            bpy.ops.object.select_all(action='DESELECT')
            for q in g:q.select_set(True)
            bpy.context.view_layer.objects.active=g[0];bpy.ops.object.join()
        q=g[0];only(q);bpy.ops.object.transform_apply(location=True,rotation=True,scale=True);lo,hi=bbl(q);c=[lo[i]+(hi[i]-lo[i])*anchor[i] for i in range(3)];q.data.transform(Matrix.Translation([-x for x in c]));q.location=c;L.append(q)
    return L
def plane(size=1,loc=(0,0,0),sx=1,sy=1):
    bpy.ops.mesh.primitive_plane_add(size=size,location=loc);o=bpy.context.object;o.scale=(sx,sy,1);return o
def sphere(r,loc=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=r,location=loc);o=bpy.context.object;bpy.ops.object.shade_smooth();return o
# ---------- look
def M(name,col,rough=.6,metal=0.,coat=0.,bump=None,emit=None,spec=None,sheen=0.):
    m=bpy.data.materials.new(name);m.use_nodes=True;T=m.node_tree;b=T.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    if coat:b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.05
    if spec is not None:b.inputs['Specular IOR Level'].default_value=spec
    if sheen:b.inputs['Sheen Weight'].default_value=sheen
    if emit:b.inputs['Emission Color'].default_value=(*emit[0],1);b.inputs['Emission Strength'].default_value=emit[1]
    if bump:
        t=T.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=bump[0];t.inputs['Detail'].default_value=9;bp=T.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump[1];bp.inputs['Distance'].default_value=.02
        T.links.new(t.outputs['Fac'],bp.inputs['Height']);T.links.new(bp.outputs['Normal'],b.inputs['Normal'])
    return m
def setm(o,m):o.data.materials.clear();o.data.materials.append(m);return o
def world(col,strength=1.):
    w=bpy.data.worlds.new('w');w.use_nodes=True;bg=w.node_tree.nodes['Background'];bg.inputs[0].default_value=(*col,1);bg.inputs[1].default_value=strength;bpy.context.scene.world=w;return bg
_PQ={}
def look(o,eye,tgt,roll=0.):
    eye=Vector(eye);q=(Vector(tgt)-eye).to_track_quat('-Z','Y')@Quaternion((0,0,1),roll);p=_PQ.get(o.name)
    if p is not None and p.dot(q)<0:q.negate()
    _PQ[o.name]=q.copy();o.rotation_mode='QUATERNION';o.location=eye;o.rotation_quaternion=q
def key(o,g,*paths):
    for p in paths or('location','rotation_quaternion' if o.rotation_mode=='QUATERNION' else 'rotation_euler','scale'):o.keyframe_insert(p,frame=g)
def camera(lens=85,ortho=None):
    c=bpy.data.cameras.new('c');c.lens=lens;c.sensor_fit='HORIZONTAL';c.sensor_width=36
    if ortho:c.type='ORTHO';c.ortho_scale=ortho
    o=bpy.data.objects.new('c',c);bpy.context.scene.collection.objects.link(o);bpy.context.scene.camera=o;o.rotation_mode='QUATERNION';return o
def area(loc,tgt,power,size,col=(1,1,1),sy=None,spread=None):
    l=bpy.data.lights.new('l','AREA');l.energy=power;l.size=size;l.color=col
    if sy:l.shape='RECTANGLE';l.size_y=sy
    if spread:l.spread=spread
    o=bpy.data.objects.new('l',l);bpy.context.scene.collection.objects.link(o);look(o,loc,tgt);return o
def sun(d,energy,angle=1.,col=(1,1,1)):
    l=bpy.data.lights.new('s','SUN');l.energy=energy;l.angle=radians(angle);l.color=col;o=bpy.data.objects.new('s',l);bpy.context.scene.collection.objects.link(o);look(o,(0,0,0),d);return o
def orbit(tgt,dist,az,el):
    a,e=radians(az),radians(el);return Vector(tgt)+Vector((sin(a)*cos(e),-cos(a)*cos(e),sin(e)))*dist
RED=((.36,.02,.015),.18)
def redball(r):
    o=sphere(r);setm(o,M('dot',RED[0],RED[1],coat=1));return o

def prism(P,th,loc=(0,0,0)):
    N=len(P);V=[(x,y,0) for x,y in P]+[(x,y,th) for x,y in P];F=[list(range(N))[::-1],list(range(N,2*N))]+[(i,(i+1)%N,N+(i+1)%N,N+i) for i in range(N)]
    me=bpy.data.meshes.new('pr');me.from_pydata(V,[],F);o=bpy.data.objects.new('pr',me);bpy.context.scene.collection.objects.link(o);o.location=loc;return o
def rr(w,h,r,n=24):
    P=[]
    for cx,cy,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for k in range(n+1):a=radians(a0+90*k/n);P.append((cx+r*cos(a),cy+r*sin(a)))
    return P
def along(P,step):
    P=P+[P[0]];L=[0.]
    for a,b in zip(P,P[1:]):L.append(L[-1]+math.hypot(b[0]-a[0],b[1]-a[1]))
    n=int(round(L[-1]/step));O=[];j=0
    for i in range(n):
        s=L[-1]*i/n
        while L[j+1]<s:j+=1
        u=(s-L[j])/max(L[j+1]-L[j],1e-9);O.append((P[j][0]+(P[j+1][0]-P[j][0])*u,P[j][1]+(P[j+1][1]-P[j][1])*u))
    return O
def bars(segs,w,th,z=0.):
    V=[];F=[]
    for (x0,y0),(x1,y1) in segs:
        dx,dy=x1-x0,y1-y0;L=math.hypot(dx,dy);ux,uy=dx/L,dy/L;nx,ny=-uy*w/2,ux*w/2;x0-=ux*w/2;y0-=uy*w/2;x1+=ux*w/2;y1+=uy*w/2;i=len(V)
        V+=[(x0+nx,y0+ny,z),(x1+nx,y1+ny,z),(x1-nx,y1-ny,z),(x0-nx,y0-ny,z),(x0+nx,y0+ny,z+th),(x1+nx,y1+ny,z+th),(x1-nx,y1-ny,z+th),(x0-nx,y0-ny,z+th)]
        F+=[(i+3,i+2,i+1,i),(i+4,i+5,i+6,i+7),(i,i+1,i+5,i+4),(i+1,i+2,i+6,i+5),(i+2,i+3,i+7,i+6),(i+3,i,i+4,i+7)]
    me=bpy.data.meshes.new('bars');me.from_pydata(V,[],F);o=bpy.data.objects.new('bars',me);bpy.context.scene.collection.objects.link(o);return o
def disc(r,loc,n=48,th=0.):
    return prism([(r*cos(2*pi*k/n),r*sin(2*pi*k/n)) for k in range(n)],max(th,1e-4),loc)
def join(L):
    bpy.ops.object.select_all(action='DESELECT')
    for q in L:q.select_set(True)
    bpy.context.view_layer.objects.active=L[0];bpy.ops.object.join();return L[0]
def gworld(dcol,ds,gcol,gs):
    w=bpy.data.worlds.new('w');w.use_nodes=True;T=w.node_tree;bg=T.nodes['Background'];bg.inputs[0].default_value=(*dcol,1);bg.inputs[1].default_value=ds
    b2=T.nodes.new('ShaderNodeBackground');b2.inputs[0].default_value=(*gcol,1);b2.inputs[1].default_value=gs;lp=T.nodes.new('ShaderNodeLightPath');mx=T.nodes.new('ShaderNodeMixShader')
    T.links.new(lp.outputs['Is Glossy Ray'],mx.inputs[0]);T.links.new(bg.outputs[0],mx.inputs[1]);T.links.new(b2.outputs[0],mx.inputs[2]);T.links.new(mx.outputs[0],T.nodes['World Output'].inputs['Surface']);bpy.context.scene.world=w
def emis(m):return m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']

QDOWN=Quaternion((1,0,0,0))
def camblend(cam,e0,q0,e1,t1,v,roll=0.):            # from a pose locked onto a picture (e0,q0) into a normal look-at move, without the roll snapping
    e1=Vector(e1);q1=(Vector(t1)-e1).to_track_quat('-Z','Y')@Quaternion((0,0,1),roll)
    if q0.dot(q1)<0:q1.negate()
    q=q0.slerp(q1,v);p=_PQ.get(cam.name)
    if p is not None and p.dot(q)<0:q.negate()
    _PQ[cam.name]=q.copy();cam.rotation_mode='QUATERNION';cam.location=lerp(e0,e1,v);cam.rotation_quaternion=q

def piece(uv,w,h,c,z):                               # one cut-out part of a picture sheet (uv polygon), origin at its own centre
    cu=sum(p[0] for p in uv)/len(uv);cv=sum(p[1] for p in uv)/len(uv);me=bpy.data.meshes.new('pc');me.from_pydata([((u-cu)*w,(v-cv)*h,0) for u,v in uv],[],[list(range(len(uv)))]);l=me.uv_layers.new(name='UVMap')
    for i,p in enumerate(uv):l.data[i].uv=p
    o=bpy.data.objects.new('pc',me);bpy.context.scene.collection.objects.link(o);o.location=(c[0]+(cu-.5)*w,c[1]+(cv-.5)*h,z);return o
def torus(R,r,loc=(0,0,0),seg=64):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=seg,minor_segments=20,location=loc);o=bpy.context.object;bpy.ops.object.shade_smooth();return o

# ---------- episode 2 additions
def clipsq(P):                                       # clip a polygon to the unit square
    for ax,lim,sg in((0,0.,1),(0,1.,-1),(1,0.,1),(1,1.,-1)):
        Q=[];n=len(P)
        for i in range(n):
            a,b=P[i],P[(i+1)%n];da=sg*(a[ax]-lim);db_=sg*(b[ax]-lim)
            if da>=0:Q.append(a)
            if (da>=0)!=(db_>=0):t=da/(da-db_);Q.append((a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t))
        P=Q
        if len(P)<3:return []
    return P
def qlook(eye,tgt,roll=0.):return (Vector(tgt)-Vector(eye)).to_track_quat('-Z','Y')@Quaternion((0,0,1),roll)
def rig(eye,q,lens,dist):                            # an empty in front of a camera pose; its local XY plane, width W, exactly fills the 4:3 frame
    e=empty(Vector(eye)+q@Vector((0,0,-dist)));e.rotation_mode='QUATERNION';e.rotation_quaternion=q;return e,dist*36/lens
def grid(w,h,nx,ny):                                 # a picture sheet as a deformable grid, origin at its centre
    V=[((i/nx-.5)*w,(j/ny-.5)*h,0) for j in range(ny+1) for i in range(nx+1)];F=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]
    me=bpy.data.meshes.new('grid');me.from_pydata(V,[],F);l=me.uv_layers.new(name='UVMap')
    for p in me.polygons:
        p.use_smooth=True
        for li in p.loop_indices:v=V[me.loops[li].vertex_index];l.data[li].uv=(v[0]/w+.5,v[1]/h+.5)
    o=bpy.data.objects.new('grid',me);bpy.context.scene.collection.objects.link(o);return o,np.array(V,dtype=np.float64)
def setco(o,co):o.data.vertices.foreach_set('co',np.asarray(co,dtype=np.float32).ravel());o.data.update()
def polar(R,nr,ns,z=0.):                             # a disc as rings x segments, for skins that ripple
    V=[(0,0,z)]+[(R*(i+1)/nr*cos(2*pi*k/ns),R*(i+1)/nr*sin(2*pi*k/ns),z) for i in range(nr) for k in range(ns)];F=[(0,1+k,1+(k+1)%ns) for k in range(ns)]
    F+=[(1+i*ns+k,1+(i+1)*ns+k,1+(i+1)*ns+(k+1)%ns,1+i*ns+(k+1)%ns) for i in range(nr-1) for k in range(ns)]
    me=bpy.data.meshes.new('skin');me.from_pydata(V,[],F)
    for p in me.polygons:p.use_smooth=True
    o=bpy.data.objects.new('skin',me);bpy.context.scene.collection.objects.link(o);return o,np.array(V,dtype=np.float64)
def lathe(prof,n=96,loc=(0,0,0)):                    # surface of revolution around Z from a (radius,z) profile
    m=len(prof);V=[(r*cos(2*pi*k/n),r*sin(2*pi*k/n),z) for r,z in prof for k in range(n)];F=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(m-1) for k in range(n)]
    me=bpy.data.meshes.new('lathe');me.from_pydata(V,[],F)
    for p in me.polygons:p.use_smooth=True
    o=bpy.data.objects.new('lathe',me);bpy.context.scene.collection.objects.link(o);o.location=loc;return o
def cyl(r,d,loc=(0,0,0),n=48,r2=None):
    bpy.ops.mesh.primitive_cone_add(vertices=n,radius1=r,radius2=r if r2 is None else r2,depth=d,location=loc);o=bpy.context.object;bpy.ops.object.shade_smooth()
    try:o.data.use_auto_smooth=True
    except Exception:pass
    m=o.modifiers.new('e','EDGE_SPLIT');m.split_angle=radians(40);return o
def box(sx,sy,sz,loc=(0,0,0),bev=0.):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.scale=(sx,sy,sz);bpy.ops.object.transform_apply(scale=True)
    if bev:m=o.modifiers.new('b','BEVEL');m.width=bev;m.segments=3;bpy.ops.object.shade_smooth()
    return o
def woodm(c0=(.30,.15,.06),c1=(.62,.38,.18),sc=(1.2,7,7),rough=.5,coat=0.):
    m=bpy.data.materials.new('wood');m.use_nodes=True;T=m.node_tree;b=T.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=rough
    if coat:b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.06
    tc=T.nodes.new('ShaderNodeTexCoord');mp=T.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=sc;wv=T.nodes.new('ShaderNodeTexNoise');wv.inputs['Scale'].default_value=3.2;wv.inputs['Detail'].default_value=6;wv.inputs['Distortion'].default_value=.8
    rp=T.nodes.new('ShaderNodeValToRGB');e=rp.color_ramp.elements;e[0].position=.36;e[0].color=(*c0,1);e[1].position=.66;e[1].color=(*c1,1)
    T.links.new(tc.outputs['Object'],mp.inputs[0]);T.links.new(mp.outputs[0],wv.inputs['Vector']);T.links.new(wv.outputs['Fac'],rp.inputs['Fac']);T.links.new(rp.outputs['Color'],b.inputs['Base Color'])
    bp=T.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.12;T.links.new(wv.outputs['Fac'],bp.inputs['Height']);T.links.new(bp.outputs['Normal'],b.inputs['Normal']);return m
def lkey(l,g,e):l.data.energy=e;l.data.keyframe_insert('energy',frame=g)
def glyphs(txt,fn,cap,ext,bev=.004,trk=1.,at=(0,0,0),anchor=(0,0,0),width=None):   # a line of type as separate letter objects, each with its origin at its own centre
    o=text(txt,fn,cap,ext,bev,trk,width=width);place(o,anchor,at);return split(o,(.5,.5,0))

CJK=os.environ.get('CJK',os.path.join(HERE,'cjk'))
def cglyph(ch,fn,h,ext,bev=0.):                     # one CJK character as a mesh of height h, origin at its centre
    c=bpy.data.curves.new('g','FONT');c.body=ch;c.font=bpy.data.fonts.load(os.path.join(CJK,fn),check_existing=True);c.size=1;c.extrude=ext/2;c.bevel_depth=bev;c.bevel_resolution=2;c.resolution_u=10;o=bpy.data.objects.new('g',c);bpy.context.scene.collection.objects.link(o)
    bpy.context.view_layer.update();s=h/max(o.dimensions.y,1e-6);c.size=s;c.extrude=ext/2;only(o);bpy.ops.object.convert(target='MESH');o=bpy.context.object;return place(o,(.5,.5,0))
def stamp(o,g,b,t,z0,d=.16,big=1.4):                # ink-stamp entrance: drops and shrinks onto the surface at beat t
    u=(b-t)/d;v=eo(u) if u>0 else 0.;s=big-(big-1)*v if u>0 else .001;o.scale=(s,s,1);o.location.z=z0+.6*(1-v);key(o,g,'scale','location')

def band(A,B,z=0.,th=.03):                           # a flat ribbon between two point rows A and B (same length), as quads with a little thickness
    n=len(A);V=[(x,y,z+th) for x,y in A]+[(x,y,z+th) for x,y in B]+[(x,y,z) for x,y in A]+[(x,y,z) for x,y in B];F=[]
    for i in range(n-1):F+=[(i,i+1,n+i+1,n+i),(2*n+i+1,2*n+i,i,i+1),(n+i,n+i+1,3*n+i+1,3*n+i)]
    me=bpy.data.meshes.new('band');me.from_pydata(V,[],F);o=bpy.data.objects.new('band',me);bpy.context.scene.collection.objects.link(o);only(o);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.normals_make_consistent(inside=False);bpy.ops.object.mode_set(mode='OBJECT');return o

def ff(k):return [f for f in sorted(os.listdir(FD)) if f.lower().startswith(k.lower())][0]
def rod(p0,p1,r,n=10):
    p0,p1=Vector(p0),Vector(p1);d=p1-p0;o=cyl(r,d.length,(p0+p1)/2,n);o.rotation_mode='QUATERNION';o.rotation_quaternion=d.to_track_quat('Z','Y');return o

def flat(polys,z=0.):                                # many flat polygons as one mesh (patterns)
    V=[];F=[]
    for P in polys:i=len(V);V+=[(x,y,z) for x,y in P];F.append(list(range(i,i+len(P))))
    me=bpy.data.meshes.new('flat');me.from_pydata(V,[],F);o=bpy.data.objects.new('flat',me);bpy.context.scene.collection.objects.link(o);return o
def circ(x,y,r,n=14,sx=1.,rot=0.):return [(x+r*sx*cos(2*pi*k/n)*cos(rot)-r*sin(2*pi*k/n)*sin(rot),y+r*sx*cos(2*pi*k/n)*sin(rot)+r*sin(2*pi*k/n)*cos(rot)) for k in range(n)]
def ringmesh(r0,r1,W,H,n=160):                       # a ring of a picture sheet, cut off by the sheet's own edges
    V=[];Bf=lambda a:min(W/2/max(abs(cos(a)),1e-6),H/2/max(abs(sin(a)),1e-6))
    for k in range(n+1):
        a=2*pi*k/n;B_=Bf(a)
        for r in(min(r0,B_),min(r1,B_)):V.append((r*cos(a),r*sin(a),0))
    me=bpy.data.meshes.new('ring');me.from_pydata(V,[],[(2*k,2*k+1,2*k+3,2*k+2) for k in range(n)]);l=me.uv_layers.new(name='UVMap')
    for p in me.polygons:
        for li in p.loop_indices:v=V[me.loops[li].vertex_index];l.data[li].uv=(v[0]/W+.5,v[1]/H+.5)
    o=bpy.data.objects.new('ring',me);bpy.context.scene.collection.objects.link(o);return o
def point(loc,power,col=(1,1,1),r=.05,parent=None):  # a bare bulb
    l=bpy.data.lights.new('p','POINT');l.energy=power;l.color=col;l.shadow_soft_size=r;o=bpy.data.objects.new('p',l);bpy.context.scene.collection.objects.link(o);o.location=loc
    if parent:o.parent=parent
    return o
def spot(loc,tgt,power,ang=40,col=(1,1,1),r=.02,blend=.4):
    l=bpy.data.lights.new('s','SPOT');l.energy=power;l.color=col;l.shadow_soft_size=r;l.spot_size=radians(ang);l.spot_blend=blend;o=bpy.data.objects.new('s',l);bpy.context.scene.collection.objects.link(o);look(o,loc,tgt);return o
def ekey(m,g,v):s=emis(m);s.default_value=v;s.keyframe_insert('default_value',frame=g)
def surge(b,T,p=2.6,settle=.6,lean=.72,keep=.86):   # progress through accent times T: snaps forward on each accent, decelerates, holds still, then leans into the next one
    if b<=T[0]:return 0.
    if b>=T[-1]:return float(len(T)-1)
    i=max(k for k,t in enumerate(T) if b>=t);u=(b-T[i])/(T[i+1]-T[i]);q=keep*(1-(1-min(u/settle,1.))**p)
    if u>lean:q+=(1-keep)*((u-lean)/(1-lean))**2.2
    return i+q
def wsurge(b,b0,b1,step=2.):
    T=[b0+step*k for k in range(int(round((b1-b0)/step))+1)];return surge(b,T)/(len(T)-1)
def wflow(b,b0,b1,step=2.,amp=.35,push=.15):       # the steady drift never stops; on top of it a surge on every accent, and a lean into the cut at the end
    T=[b0+step*k for k in range(int(round((b1-b0)/step))+1)];return (cl((b-b0)/(b1-b0))+amp*surge(b,T)/(len(T)-1)+push*cl((b-(b1-.75))/.75)**2.5)/1.2
def motes(n,box,seed=0,r=(.008,.018),col=(.9,.87,.8)):  # dust in the air: only seen where light passes through it
    rg=np.random.default_rng(seed);V=[];F=[]
    for k in range(n):
        c=np.array([rg.uniform(a,b) for a,b in box]);s=rg.uniform(*r);i=len(V);V+=[tuple(c+np.array(p)*s) for p in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))];F+=[(i+a,i+b_,i+c_) for a,b_,c_ in((0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5))]
    me=bpy.data.meshes.new('motes');me.from_pydata(V,[],F);o=bpy.data.objects.new('motes',me);bpy.context.scene.collection.objects.link(o);setm(o,M('mote%d'%seed,col,.6));o.visible_shadow=False;return o
def drift(L,g,t):
    for k,o in enumerate(L):o.location=((.10-.17*k)*t,(.05+.03*k)*t,(.035-.06*k)*t+.06*sin(t*.9+k));o.keyframe_insert('location',frame=g)
def orb(eye,tgt,yaw,zoom=1.):                        # swing a camera position around its target (yaw about Z) and pull it in
    e=Vector(eye);t=Vector(tgt);d=e-t;c,s_=cos(yaw),sin(yaw);return t+Vector((d.x*c-d.y*s_,d.x*s_+d.y*c,d.z))*zoom
def FL(name,col,s=1.):return M(name,(0,0,0),1.,emit=(col,s),spec=0.)          # flat, unlit colour (2D animation look)
def curtain(sd,W=9.,H=11.,y=-2.4,mat=None):          # one half of a stage curtain; origin at its outer edge, so scale.x opens and closes it
    nx=110;V=[(sd*(-(i/nx*W)),.24*sin(i/nx*W*5.2)+.09*sin(i/nx*W*13.+1.),j*H) for j in range(2) for i in range(nx+1)];F=[(i,i+1,nx+2+i,nx+1+i) for i in range(nx)]
    me=bpy.data.meshes.new('curt');me.from_pydata(V,[],F);o=bpy.data.objects.new('curt',me);bpy.context.scene.collection.objects.link(o);o.location=(sd*W,y,0)
    for p in me.polygons:p.use_smooth=True
    return setm(o,mat) if mat else o
def cglyph2(ch,fn,h,off=0.,ext=0.):                  # a flat CJK glyph, optionally fattened (off) to sit behind as an outline; same placement as cglyph
    c=bpy.data.curves.new('g','FONT');c.body=ch;c.font=bpy.data.fonts.load(os.path.join(CJK,fn),check_existing=True);c.size=1;c.resolution_u=10;o=bpy.data.objects.new('g',c);bpy.context.scene.collection.objects.link(o)
    bpy.context.view_layer.update();s=h/max(o.dimensions.y,1e-6);c.size=s;c.extrude=ext/2;only(o);bpy.ops.object.convert(target='MESH');o=bpy.context.object;place(o,(.5,.5,0));loc=Vector(o.location)
    if off:
        c2=bpy.data.curves.new('g','FONT');c2.body=ch;c2.font=bpy.data.fonts.load(os.path.join(CJK,fn),check_existing=True);c2.size=s;c2.resolution_u=10;c2.extrude=.0005;c2.bevel_depth=off;c2.bevel_resolution=0;o2=bpy.data.objects.new('g',c2);bpy.context.scene.collection.objects.link(o2);only(o2);bpy.ops.object.convert(target='MESH');o2=bpy.context.object;bpy.context.view_layer.update()
        only(o);bpy.ops.object.origin_set(type='ORIGIN_GEOMETRY',center='BOUNDS');only(o2);bpy.ops.object.origin_set(type='ORIGIN_GEOMETRY',center='BOUNDS');o2.location=o.location;return o,o2
    return o
def _grad(name,stops,strength,build):
    m=bpy.data.materials.new(name);m.use_nodes=True;T=m.node_tree;N=T.nodes;N.clear();o=N.new('ShaderNodeOutputMaterial');em=N.new('ShaderNodeEmission');em.inputs[1].default_value=strength;cr=N.new('ShaderNodeValToRGB');e=cr.color_ramp.elements
    while len(e)<len(stops):e.new(.5)
    for k,(p,c) in enumerate(stops):e[k].position=p;e[k].color=(*c,1)
    tc=N.new('ShaderNodeTexCoord');T.links.new(build(T,N,tc),cr.inputs[0]);T.links.new(cr.outputs[0],em.inputs[0]);T.links.new(em.outputs[0],o.inputs[0]);return m
def gradY(name,stops,y0,y1,strength=1.):             # flat colour that changes along the shape's own Y
    def b(T,N,tc):
        s=N.new('ShaderNodeSeparateXYZ');T.links.new(tc.outputs['Object'],s.inputs[0]);mr=N.new('ShaderNodeMapRange');mr.inputs[1].default_value=y0;mr.inputs[2].default_value=y1;T.links.new(s.outputs['Y'],mr.inputs[0]);return mr.outputs[0]
    return _grad(name,stops,strength,b)
def gradR(name,stops,c,R,strength=1.):               # flat colour that changes with the distance from a point (a glow)
    def b(T,N,tc):
        v=N.new('ShaderNodeVectorMath');v.operation='SUBTRACT';v.inputs[1].default_value=(c[0],c[1],0);T.links.new(tc.outputs['Object'],v.inputs[0]);l=N.new('ShaderNodeVectorMath');l.operation='LENGTH';T.links.new(v.outputs[0],l.inputs[0]);mr=N.new('ShaderNodeMapRange');mr.inputs[2].default_value=R;T.links.new(l.outputs['Value'],mr.inputs[0]);return mr.outputs[0]
    return _grad(name,stops,strength,b)
def star4(x,y,r,k=.16,n=4,rot=0.):return [(x+(r if i%2==0 else r*k)*cos(rot+pi*i/n),y+(r if i%2==0 else r*k)*sin(rot+pi*i/n)) for i in range(2*n)]
def rect(x0,y0,x1,y1):return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
def glow(name,col,s=1.):                             # see-through light (a soft lens disc): transparent mixed with emission; key the mix to switch it on
    m=bpy.data.materials.new(name);m.use_nodes=True;T=m.node_tree;N=T.nodes;N.clear();o=N.new('ShaderNodeOutputMaterial');mx=N.new('ShaderNodeMixShader');tr=N.new('ShaderNodeBsdfTransparent');em=N.new('ShaderNodeEmission');em.inputs[0].default_value=(*col,1);em.inputs[1].default_value=s
    T.links.new(tr.outputs[0],mx.inputs[1]);T.links.new(em.outputs[0],mx.inputs[2]);T.links.new(mx.outputs[0],o.inputs[0]);mx.inputs[0].default_value=0.;return m,mx
def fkey(mx,g,v):mx.inputs[0].default_value=v;mx.inputs[0].keyframe_insert('default_value',frame=g)
def fog(size,loc,dens,aniso=.5):                     # a box of thin haze, so beams of light show
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.scale=size;m=bpy.data.materials.new('fog');m.use_nodes=True;T=m.node_tree;N=T.nodes;N.clear();out=N.new('ShaderNodeOutputMaterial');v=N.new('ShaderNodeVolumeScatter');v.inputs['Density'].default_value=dens;v.inputs['Anisotropy'].default_value=aniso;T.links.new(v.outputs[0],out.inputs['Volume']);setm(o,m);return o
