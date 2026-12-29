# NOD - one unbroken take on a charcoal wall. Type rises out of the wall on the kicks, a red ball leads the camera from line to line.
# blender -b -P film.py -- OUT F0 F1 PCT SAMPLES     (or python3 film.py OUT f1+f2+.. PCT SAMPLES with the bpy module)
import bpy,sys,math,os,time
from math import sin,cos,pi
from mathutils import Vector,Matrix
A=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
OUT=A[0];FR=[int(x) for x in A[1].split('+')] if '+' in A[1] or len(A)==4 else list(range(int(A[1]),int(A[2])));PCT,SMP=int(A[-2]),int(A[-1])
FONT=os.environ.get('FONT','/tmp/claude-0/s/567922471561/scratchpad/ten/fonts/ArchivoBlack-Regular.ttf');LIM=float(os.environ.get('LIM','1e9'));T0=time.time()
FPS=30;SPB=FPS*60/130.61;NF=int(16.8*FPS);R=.17
cl=lambda x,a=0.,b=1.:min(b,max(a,x));sm=lambda u:(lambda u:u*u*(3-2*u))(cl(u))
def back(u):u=cl(u);c=1.9;return 1+(c+1)*(u-1)**3+c*(u-1)**2
def nodf(u):return 0. if u<=0 or u>=1 else sin(pi*u**.55)**1.4
KK=lambda s:[s,s+1,s+2,s+2.75,s+3.5]
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'
def mat(n,c,r,coat=0,bump=0):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r
    if coat:b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.06
    if bump:
        t=m.node_tree.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=bump[0];t.inputs['Detail'].default_value=8;bp=m.node_tree.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump[1];bp.inputs['Distance'].default_value=.02
        m.node_tree.links.new(t.outputs['Fac'],bp.inputs['Height']);m.node_tree.links.new(bp.outputs['Normal'],b.inputs['Normal'])
    return m
ML=mat('let',(.80,.77,.70),.55,bump=(220,.10));MW=mat('wall',(.035,.036,.04),.75,bump=(160,.16));MD=mat('dot',(.62,.015,.01),.22,coat=1)
fnt=bpy.data.fonts.load(FONT);EV={}                    # object name -> dict(T, up, rise[], hide[], press[], nod[])
def only(o):
    bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
def bbox(o):
    v=[o.matrix_world@x.co for x in o.data.vertices];return min(p.x for p in v),max(p.x for p in v),min(p.y for p in v),max(p.y for p in v),min(p.z for p in v),max(p.z for p in v)
def rawline(txt,k,x,y,thick=.24):                      # mesh of one line, baseline at y, left edge near x
    c=bpy.data.curves.new('t','FONT');c.body=txt;c.font=fnt;c.extrude=thick/2/k;c.bevel_depth=.016/k;c.bevel_resolution=3;c.resolution_u=16;o=bpy.data.objects.new('t',c);S.collection.objects.link(o)
    o.scale=(k,k,k);o.location=(x,y,0);bpy.context.view_layer.update();only(o);bpy.ops.object.convert(target='MESH');o=bpy.context.object;o.data.transform(o.matrix_world);o.matrix_world=Matrix();o.data.materials.clear();o.data.materials.append(ML);return o
def finish(o,up):
    bpy.context.view_layer.update();x0,x1,y0,y1,z0,z1=bbox(o);o.data.transform(Matrix.Translation((-(x0+x1)/2,-y0,-z0)));o.location=((x0+x1)/2,y0,0);EV[o.name]=dict(T=z1-z0,up=up,rise=[],hide=[],press=[],nod=[]);return o
def letters(o,up):
    only(o);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.separate(type='LOOSE');bpy.ops.object.mode_set(mode='OBJECT');P=sorted(bpy.context.selected_objects,key=lambda q:bbox(q)[0]);G=[]
    for p in P:
        b=bbox(p)
        if G and b[0]<G[-1][1]-.25*(b[1]-b[0]):G[-1][0].append(p);G[-1][1]=max(G[-1][1],b[1])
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
def block(lines,wd,cx,cy,up=False,gap=.24):            # left aligned block centred on (cx,cy) ; returns lines of letters + geometry
    k=wd/max(width(t)[0] for t in lines);cap=CAP*k;pitch=cap*(1+gap);n=len(lines);top=cy+(n*pitch-cap*gap)/2;B=[]
    for i,t in enumerate(lines):
        base=top-cap-i*pitch;L=letters(rawline(t,k,cx-wd/2,base),up);x1=max(l.location.x+l.dimensions.x/2 for l in L);B.append(dict(L=L,base=base,x0=cx-wd/2,x1=x1,cap=cap,end=(x1+R+.10,base+R)))
    return B
def ev(L,kind,t,*a,stag=0.):
    for i,o in enumerate(L):EV[o.name][kind].append((t+stag*i,)+a)
flat=lambda B:[o for l in B for o in l['L']]
# ---------------- the wall
C1=(0,0);S1=block(['TRY','NOT','TO','NOD'],3.3,*C1);B1=S1[-1]['end']
for l,t in zip(S1,(0,1,2,2.75)):ev(l['L'],'rise',t,stag=.05)
for i,l in enumerate(S1):ev(l['L'],'nod',3.5+.05*(3-i),.30,.55)
PD=[(B1[0]+.62*(i+1),B1[1]) for i in range(5)];DG=[]
for i,p in enumerate(PD):
    o=rawline(str(i+1),.36/CAP,0,0,.14);b=bbox(o);o.data.transform(Matrix.Translation((p[0]-(b[0]+b[1])/2,p[1]+.30-b[2],0)));o=finish(o,False);DG.append(o);ev([o],'rise',KK(4)[i]-.04)
C3=(10.5,.4);S3=block(["DON'T",'MOVE'],3.3,*C3,up=True);B3=S3[-1]['end']
def dist(o,p):return math.hypot(o.location.x-p[0],o.location.y+o.dimensions.y/2-p[1])
for o in flat(S3):
    d=dist(o,B3);EV[o.name]['press'].append((8+.05*d,.09))
    for t,a in zip(KK(8)[1:],(.14,.24,.34,.46)):EV[o.name]['nod'].append((t+.045*d,a,.5))
C4=(10.5,-11);S4=block(['STILL','NOT','MOVING?'],3.5,*C4);Q4=[(l['x0']-.36,l['base']+l['cap']/2) for l in S4]
for l,t in zip(S4,(12,13,14)):ev(l['L'],'rise',t,stag=.045)
F4=flat(S4)[::-1]
for j,o in enumerate(F4):EV[o.name]['hide'].append((15+.125*int(j*8/len(F4)),))
C5=(0,-11);S5=block(['LIAR'],3.5,*C5,up=True);B5=S5[0]['end']
for t in KK(16)[1:]:ev(S5[0]['L'],'nod',t,.55,.5,stag=.05)
for t in KK(20)[1:]:ev(S5[0]['L'],'nod',t,.50,.5,stag=.05)
W0=rawline('NOD',.42/CAP,0,0,.16);W0=finish(W0,False);FW=[]
for r in range(-7,8):
    for c in range(-2,3):
        if abs(c)<=1 and abs(r)<=1:continue
        o=W0.copy();S.collection.objects.link(o);o.location=(C5[0]+c*2.3,C5[1]+r*1.38-.21,0);EV[o.name]=dict(T=EV[W0.name]['T'],up=False,rise=[],hide=[],press=[],nod=[]);d=math.hypot(c*2.3,r*1.38)
        EV[o.name]['rise'].append((20+.035*d,))
        for t in KK(20)[1:]:EV[o.name]['nod'].append((t+.03*d,.85,.5))
        FW.append(o)
EV[W0.name]['up']=False;W0.location=(0,60,0)
C7=(-12,-10.5);S7=block(['YOUR','HEAD','IS','STILL','GOING'],3.0,*C7);R7=[l['end'] for l in S7]
for i,(l,t) in enumerate(zip(S7,KK(24))):
    ev(l['L'],'rise',t-.03,stag=.035)
    for t2 in KK(28):ev(l['L'],'nod',t2+.07*i,.5,.5)
C9=(-12,-21.5);S9=block(['YOU','NODDED'],3.4,*C9,up=True);B9=S9[-1]['end']
for o in flat(S9):EV[o.name]['press'].append((32+.05*dist(o,B9),.08));EV[o.name]['nod'].append((33,.42,1.1))
bpy.ops.mesh.primitive_plane_add(size=500,location=(0,-10,0));bpy.context.object.data.materials.append(MW)
bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=R);BALL=bpy.context.object;bpy.ops.object.shade_smooth();BALL.data.materials.append(MD)
# ---------------- the ball: landings (beat, spot, hop height, hop length in beats)
LD=[(3.5,B1,0,0)]+[(t,PD[i],h,.5 if i==0 else min(.75,t-KK(4)[i-1])) for i,(t,h) in enumerate(zip(KK(4),(.30,.42,.52,.60,.70)))]+[(8,B3,2.0,.5)]+[(t,B3,h,.42) for t,h in zip(KK(8)[1:],(.3,.4,.45,.55))]
LD+=[(12,Q4[0],2.2,.5),(13,Q4[1],.8,.5),(14,Q4[2],.8,.5),(16,B5,2.8,.45)]+[(t,B5,h,.42) for t,h in zip(KK(16)[1:]+KK(20),(.35,.4,.4,.5,.45,.45,.5,.5,.55))]
LD+=[(24,R7[0],3.0,.5),(25,R7[1],.7,.5),(26,R7[2],.7,.5),(26.75,R7[3],.7,.5),(27.5,R7[4],.7,.5)]+[(t,R7[4],h,.42) for t,h in zip(KK(28),(.3,.4,.4,.45,.5))]+[(32,B9,2.8,.5)]
def ball(b):
    if b<3.5:u=cl((b-3.0)/.5);return Vector((B1[0],B1[1],R+8*(1-u*u)))
    i=max(j for j in range(len(LD)) if LD[j][0]<=b);p=LD[i][1]
    if i+1<len(LD):
        t,q,h,d=LD[i+1]
        if b>t-d:u=(b-(t-d))/d;return Vector((p[0]+(q[0]-p[0])*u,p[1]+(q[1]-p[1])*u,R+h*4*u*(1-u)))
    return Vector((p[0],p[1],R))
# ---------------- camera keys (beat, eye, target) ; eased between keys
mid=lambda a,b:((a[0]+b[0])/2,(a[1]+b[1])/2)
def close(p,z=6.6,dx=-.5):return ((p[0]+dx,p[1]-3.6,z),(p[0]+dx,p[1]+.35))
CK=[(0,(.45,-5.2,21.5),(.25,.1)),(3.3,(.45,-5.0,19.6),(.25,0)),(4.0,*close(PD[0],6.4,.25)),(7.5,*close(PD[4],6.4,.1)),(8.0,*close(B3,8.5,-.9)),(8.9,(C3[0]+.4,C3[1]-4.6,18.5),(C3[0]+.25,C3[1])),(11.5,(C3[0]+.1,C3[1]-4.2,17.4),(C3[0]+.25,C3[1])),
    (12.0,(C4[0],C4[1]-4.8,19.0),C4),(15.9,(C4[0]+.15,C4[1]-4.3,17.2),C4),(16.0,*close(B5,9,-.8)),(16.8,(C5[0]+.25,C5[1]-4.2,17.5),(C5[0]+.25,C5[1])),(20.0,(C5[0]+.4,C5[1]-3.9,16.6),(C5[0]+.25,C5[1])),(21.4,(C5[0],C5[1]-7.5,38),C5),(23.5,(C5[0],C5[1]-6.8,35.5),C5)]
for i,t in enumerate(KK(24)):y=S7[i]['base']+S7[i]['cap']/2;CK.append((t,(C7[0]+.2,y-3.8,16.0),(C7[0]+.2,y-.25)))
CK+=[(28.8,(C7[0]+.2,C7[1]-5.2,23.5),(C7[0]+.2,C7[1])),(31.5,(C7[0]+.35,C7[1]-4.7,22.3),(C7[0]+.2,C7[1])),(32.0,*close(B9,9,-.8)),(32.9,(C9[0]+.3,C9[1]-4.6,19.6),(C9[0]+.3,C9[1])),(36.6,(C9[0]+.3,C9[1]-4.3,18.4),(C9[0]+.3,C9[1]))]
LIN={4.0}                                              # the tracking shot along the numbers is linear
def camera(b):
    i=max(j for j in range(len(CK)) if CK[j][0]<=b) if b>=0 else 0;i=min(i,len(CK)-2);t0,e0,g0=CK[i];t1,e1,g1=CK[i+1];u=cl((b-t0)/(t1-t0));u=u if t0 in LIN else sm(u)
    return Vector(e0).lerp(Vector(e1),u),Vector((g0[0],g0[1],0)).lerp(Vector((g1[0],g1[1],0)),u)
def energy(b):
    if b<15:return .04+.96*cl(b/.6)**.7
    if b<15.95:return 1-.9*sm((b-15)/.9)
    if b<35:return .10+.90*cl((b-15.95)/.07)
    return 0.
cam=bpy.data.cameras.new('c');cam.lens=85;cam.sensor_fit='VERTICAL';cam.sensor_height=36;co=bpy.data.objects.new('c',cam);S.collection.objects.link(co);S.camera=co;cam.dof.use_dof=True;cam.dof.aperture_fstop=2.0
def lamp(power,size):l=bpy.data.lights.new('l','AREA');l.energy=power;l.size=size;o=bpy.data.objects.new('l',l);S.collection.objects.link(o);return o
KEY=lamp(2600,5.5);KEY.data.color=(1.,.93,.84);FIL=lamp(260,10);FIL.data.color=(.85,.9,1)
def aim(o,loc,tgt):o.location=loc;o.rotation_euler=(tgt-loc).to_track_quat('-Z','Y').to_euler()
def zval(e,b):
    T=e['T']+.02;z=0. if e['up'] else -T;tr=max([t[0] for t in e['rise'] if t[0]<=b],default=None);th=max([t[0] for t in e['hide'] if t[0]<=b],default=None)
    if tr is not None and (th is None or tr>th):z=-T*(1-back((b-tr)/.28))
    if th is not None and (tr is None or th>tr):z=-T*sm((b-th)/.16)
    for t,a in e['press']:
        u=(b-t)/.34
        if 0<u<1:z-=a*sin(pi*u)**1.3
    return z
OB={n:bpy.data.objects[n] for n in EV}
for f in range(NF+1):
    b=f/SPB
    for n,e in EV.items():
        o=OB[n];z=zval(e,b);r=sum(a*nodf((b-t)/d) for t,a,d in e['nod'])
        for path,idx,v,key in(('location',2,z,'_z'),('rotation_euler',0,r,'_r')):
            if path=='location':o.location.z=v
            else:o.rotation_euler.x=v
            o.keyframe_insert(path,index=idx,frame=f)
    BALL.location=ball(b);BALL.keyframe_insert('location',frame=f);e_,g_=camera(b);aim(co,e_,g_);co.keyframe_insert('location',frame=f);co.keyframe_insert('rotation_euler',frame=f)
    fp=ball(b);fp.z=R;foc=g_.lerp(fp,.6 if e_.z<10 else .15);cam.dof.focus_distance=(e_-foc).length;cam.dof.keyframe_insert('focus_distance',frame=f)
    s=max(1.,e_.z/17.5);E=energy(b);aim(KEY,g_+Vector((-7,6,4.2))*s,g_);aim(FIL,g_+Vector((6,-7,6))*s,g_)
    for L,p in((KEY,2600),(FIL,260)):L.data.energy=p*s*s*E;L.data.keyframe_insert('energy',frame=f);L.keyframe_insert('location',frame=f);L.keyframe_insert('rotation_euler',frame=f)
w=bpy.data.worlds.new('w');w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(0,0,0,1);S.world=w
S.render.engine='CYCLES';S.cycles.samples=SMP;S.cycles.use_denoising=True;S.render.resolution_x=1080;S.render.resolution_y=1920;S.render.resolution_percentage=PCT;S.render.fps=FPS;S.frame_start=0;S.frame_end=NF
S.render.use_motion_blur=True;S.render.motion_blur_shutter=.5
if os.environ.get('GPU'):
    try:
        p=bpy.context.preferences.addons['cycles'].preferences;p.compute_device_type=os.environ['GPU'];p.get_devices()
        for d in p.devices:d.use=d.type!='CPU'
        S.cycles.device='GPU';print('GPU',[(d.name,d.use) for d in p.devices])
    except Exception as e:print('gpu fail',e)
else:S.render.threads_mode='FIXED';S.render.threads=4
try:S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
except Exception as e:print('look',e)
S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=95;os.makedirs(OUT,exist_ok=True);print('BUILT',round(time.time()-T0,1),'objects',len(EV),flush=True)
for f in FR:
    p=f'{OUT}/{f:04d}.jpg'
    if os.path.exists(p):continue
    if time.time()-T0>LIM:print('LIMIT at',f);break
    S.frame_set(f);S.render.filepath=p;bpy.ops.render.render(write_still=True)
print('DONE',len([f for f in FR if os.path.exists(f'{OUT}/{f:04d}.jpg')]),'of',len(FR),flush=True)
