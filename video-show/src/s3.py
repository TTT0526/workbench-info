# GRAVITY  (beats 8-12): real rigid bodies. Slab letters drop out of the dark and hit the floor on the kicks. Low side-on camera.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
G0,G1=110,165;F0=86;S=reset();setup(S,view='AgX - High Contrast');FN='AlfaSlabOne-Regular.ttf';CAP=1.05;TH=1.0;H=3.6;random.seed(5)
bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,-.5));floor=bpy.context.object;floor.scale=(80,80,1);setm(floor,M('floor',(.03,.031,.034),.62,bump=(60,.05)));world((.008,.009,.012),1.)
area((-4,-6,7.5),(0,0,.5),2600,3.5,(1.,.93,.84));area((6.5,5.,5.5),(0,0,.7),1500,2.,(.75,.85,1.));area((0,-9,1.2),(0,0,.8),90,6)
o=text('GRAVITY',FN,CAP,TH,.014,trk=1.1);o.rotation_euler=(pi/2,0,0);only(o);bpy.ops.object.transform_apply(rotation=True);lo,hi=bbl(o);o.location=(-(lo[0]+hi[0])/2,0,-lo[2]);bpy.ops.object.transform_apply(location=True)
L=split(o,(.5,.5,.5));assert len(L)==7,len(L);ML=M('stone',(.80,.78,.74),.8,bump=(40,.25),spec=.3)
bpy.ops.rigidbody.world_add();rw=S.rigidbody_world;rw.substeps_per_frame=20;rw.solver_iterations=30;rw.point_cache.frame_start=F0;rw.point_cache.frame_end=G1+8
only(floor);bpy.ops.rigidbody.object_add(type='PASSIVE');floor.rigid_body.collision_shape='BOX';floor.rigid_body.friction=.9;floor.rigid_body.restitution=.15
HID={};LAND=[9,9,10,10,10.75,11.5,11.5];fall=math.sqrt(2*H/9.81)*FPS
for i,(l,t) in enumerate(zip(L,LAND)):
    setm(l,ML);only(l);bpy.ops.object.origin_set(type='ORIGIN_CENTER_OF_VOLUME');l.location.z+=H;l.rotation_euler=(radians(random.uniform(-1,1)),radians(random.uniform(-3,3)),radians(random.uniform(-4,4)))
    bpy.ops.rigidbody.object_add(type='ACTIVE');rb=l.rigid_body;rb.collision_shape='CONVEX_HULL';rb.mass=40;rb.friction=.9;rb.restitution=.1;rb.use_deactivation=False;rb.collision_margin=.002;rb.angular_damping=.55
    rel=int(round(t*SPB-fall))+(i%2);l.hide_render=True;l.keyframe_insert('hide_render',frame=F0);l.hide_render=False;l.keyframe_insert('hide_render',frame=rel);HID[l.name]=rel;rb.kinematic=True;l.keyframe_insert('rigid_body.kinematic',frame=F0);l.keyframe_insert('rigid_body.kinematic',frame=rel-1);rb.kinematic=False;l.keyframe_insert('rigid_body.kinematic',frame=rel)
REC={l.name:[] for l in L}
for f in range(F0,G1+8):
    S.frame_set(f)
    for l in L:REC[l.name].append(l.matrix_world.copy())
for l in L:only(l);bpy.ops.rigidbody.object_remove()
for l in L:
    l.animation_data_clear();l.rotation_mode='QUATERNION';p=None
    l.hide_render=True;l.keyframe_insert('hide_render',frame=F0);l.hide_render=False;l.keyframe_insert('hide_render',frame=HID[l.name])
    for i,m in enumerate(REC[l.name]):
        loc,q,_=m.decompose()
        if p is not None and p.dot(q)<0:q.negate()
        p=q.copy();l.location=loc;l.rotation_quaternion=q;key(l,F0+i,'location','rotation_quaternion')
S.frame_set(F0)
R=.2;B=redball(R);BX=hi[0]-(lo[0]+hi[0])/2+R+.25;cam=camera(35)
for g in range(G0-6,G1+6):
    b=g/SPB;B.location=(BX,-.1,R+2.6*(1-cl((b-7.85)/.35))**2+.5*hop((b-8.2)/.4)+3.*cl((b-11.7)/.3)**2);key(B,g,'location')
    j=sum(.06*math.exp(-(b-t)*5)*sin((b-t)*26) for t in(9,10,10.75,11.5) if b>=t);look(cam,(2.6,-8.9,1.5-j),(.35,0,.72-.6*j));key(cam,g)
print('BUILT s3',round(time.time()-T0,1),flush=True);render(S,G0,G1,tag='grav')
