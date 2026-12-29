# GRAVITY  (beats 8-12): real rigid bodies. Slab letters drop out of the dark and hit the floor on the kicks. Low side-on camera.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
G0,G1=110,165;F0=86;S=reset();setup(S,view='AgX - High Contrast');FN='AlfaSlabOne-Regular.ttf';CAP=1.05;TH=1.0;H=3.6;random.seed(5)
bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,-.5));floor=bpy.context.object;floor.scale=(80,80,1);setm(floor,M('floor',(.03,.031,.034),.62,bump=(60,.05)));world((.008,.009,.012),1.)
LT=[(area((-4,-6,7.5),(0,0,.5),2600,3.5,(1.,.93,.84)),2600),(area((6.5,5.,5.5),(0,0,.7),1500,2.,(.75,.85,1.)),1500),(area((0,-9,1.2),(0,0,.8),90,6),90)]
o=text('GRAVITY',FN,CAP,TH,.014,trk=1.1);o.rotation_euler=(pi/2,0,0);only(o);bpy.ops.object.transform_apply(rotation=True);lo,hi=bbl(o);o.location=(-(lo[0]+hi[0])/2,0,-lo[2]);bpy.ops.object.transform_apply(location=True)
L=split(o,(.5,.5,.5));assert len(L)==7,len(L);ML=M('stone',(.80,.78,.74),.8,bump=(40,.25),spec=.3)
bpy.ops.rigidbody.world_add();rw=S.rigidbody_world;rw.substeps_per_frame=20;rw.solver_iterations=30;rw.point_cache.frame_start=F0;rw.point_cache.frame_end=G1+8
only(floor);bpy.ops.rigidbody.object_add(type='PASSIVE');floor.rigid_body.collision_shape='BOX';floor.rigid_body.friction=.9;floor.rigid_body.restitution=.15
HID={};LAND=[9,9,9,10,10,10,10];fall=math.sqrt(2*H/9.81)*FPS
for i,(l,t) in enumerate(zip(L,LAND)):
    setm(l,ML);only(l);bpy.ops.object.origin_set(type='ORIGIN_CENTER_OF_VOLUME');l.location.z+=H;l.rotation_euler=(radians(random.uniform(-1,1)),radians(random.uniform(-3,3)),radians(random.uniform(-4,4)))
    bpy.ops.rigidbody.object_add(type='ACTIVE');rb=l.rigid_body;rb.collision_shape='CONVEX_HULL';rb.mass=40;rb.friction=.9;rb.restitution=.1;rb.use_deactivation=False;rb.collision_margin=.002;rb.angular_damping=.55
    rel=int(round(t*SPB-fall))+(i%2);l.hide_render=True;l.keyframe_insert('hide_render',frame=F0);l.hide_render=False;l.keyframe_insert('hide_render',frame=rel);HID[l.name]=rel;rb.kinematic=True;l.keyframe_insert('rigid_body.kinematic',frame=F0);l.keyframe_insert('rigid_body.kinematic',frame=rel-1);rb.kinematic=False;l.keyframe_insert('rigid_body.kinematic',frame=rel)
REC={l.name:[] for l in L}
for f in range(F0,G1+8):
    S.frame_set(f)
    for l in L:REC[l.name].append(l.matrix_world.copy())
for l in L:only(l);bpy.ops.rigidbody.object_remove()
FZ=int(round(10.75*SPB));random.seed(11);DR={l.name:(Vector((random.uniform(-.5,.5),random.uniform(-.25,.5),random.uniform(1.1,1.9))),Vector((random.uniform(-1,1),random.uniform(-1,1),random.uniform(-.4,.4))).normalized(),random.uniform(.7,1.5)) for l in L}
for l in L:
    l.animation_data_clear();l.rotation_mode='QUATERNION';p=None
    l.hide_render=True;l.keyframe_insert('hide_render',frame=F0);l.hide_render=False;l.keyframe_insert('hide_render',frame=HID[l.name])
    for i,m in enumerate(REC[l.name]):
        loc,q,_=m.decompose()
        if F0+i>FZ:
            t_=(F0+i-FZ)/FPS;l0,q0,_=REC[l.name][FZ-F0].decompose();v_,ax_,w_=DR[l.name];loc=l0+v_*(t_*1.25)+Vector((0,0,.0));q=Quaternion(ax_,w_*t_)@q0
        if p is not None and p.dot(q)<0:q.negate()
        p=q.copy();l.location=loc;l.rotation_quaternion=q;key(l,F0+i,'location','rotation_quaternion')
S.frame_set(F0)
R=.2;B=redball(R);BX=hi[0]-(lo[0]+hi[0])/2+R+.25;cam=camera(35)
CW=6.4;CY=-1.9;piv=empty((0,CY,.012));card=quad(-CW/2,0,CW/2,CW*.75);card.parent=piv;pm,ptx=pipmat(emit=.62,rough=.6,back=(.8,.8,.78));setm(card,pm);E0=Vector((0,CY-CW*35/36,CW*.375+.012));TG0=Vector((0,CY,CW*.375+.012))
for g in range(G0-6,G1+6):
    b=g/SPB;B.location=(BX,-.1,R+2.6*(1-cl((b-7.85)/.35))**2+.5*hop((b-8.2)/.4)+1.3*max(b-10.75,0));key(B,g,'location')
    j=sum(.06*math.exp(-(b-t)*5)*sin((b-t)*26) for t in(9,10) if b>=t);v=sm((b-8.02)/.8);look(cam,lerp(E0,(2.6,-8.9,1.5-j),v),lerp(TG0,(.35,0,.72-.6*j),v));key(cam,g)
    u=cl((b-8.1)/.62);th=radians(90)*(1-u**2.2)+(radians(5)*hop((b-8.72)/.22) if b>8.72 else 0);piv.rotation_euler=(th,0,0);key(piv,g,'rotation_euler')
print('BUILT s3',round(time.time()-T0,1),flush=True);
def pre(g):
    b=g/SPB;k=1.
    for l,e in LT:l.data.energy=e*k
    pipemit(pm,(.62-.4*sm((b-8.25)/.5))*k);pipset(ptx,'form',g)
render(S,G0,G1,pre,tag='grav')
