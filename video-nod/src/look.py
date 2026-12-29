# premium look studies, pure code: real light, real materials (Cycles). python3 look.py A|B|C out.png pct samples
import bpy,sys,math,os
from mathutils import Vector
LOOK,OUT,PCT,SMP=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);F='/tmp/claude-0/s/567922471561/scratchpad/ten/fonts/'
CFG={'A':dict(font='ArchivoBlack-Regular.ttf',wall=(.035,.036,.04),wr=.75,let=(.80,.77,.70),lr=.55,key=(1.,.93,.84),kp=2600,fill=.10,dot=(.62,.015,.01),emit=0),
     'B':dict(font='Syne.ttf',wall=(.80,.77,.71),wr=.85,let=(.80,.77,.71),lr=.80,key=(1.,.95,.88),kp=3000,fill=.22,dot=(.70,.02,.012),emit=0),
     'C':dict(font='AbrilFatface-Regular.ttf',wall=(.012,.012,.013),wr=.32,let=(.014,.014,.015),lr=.28,key=(.95,.97,1.),kp=5200,fill=.02,dot=(.9,.03,.01),emit=14)}[LOOK]
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
def mat(n,c,r,coat=0,emit=0,bump=0):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r
    if coat:b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.06
    if emit:b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=emit
    if bump:
        t=m.node_tree.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=bump[0];t.inputs['Detail'].default_value=8;bp=m.node_tree.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump[1];bp.inputs['Distance'].default_value=.02
        m.node_tree.links.new(t.outputs['Fac'],bp.inputs['Height']);m.node_tree.links.new(bp.outputs['Normal'],b.inputs['Normal'])
    return m
ML=mat('let',CFG['let'],CFG['lr'],bump=(220,.10) if LOOK!='C' else 0,coat=.6 if LOOK=='C' else 0);MW=mat('wall',CFG['wall'],CFG['wr'],bump=(160,.16) if LOOK!='C' else (900,.02));MD=mat('dot',CFG['dot'],.22,coat=1,emit=CFG['emit'])
fnt=bpy.data.fonts.load(F+CFG['font']);L=[]
for w in('TRY','NOT','TO','NOD'):
    c=bpy.data.curves.new(w,'FONT');c.body=w;c.font=fnt;c.align_x='LEFT';c.extrude=.09;c.bevel_depth=.012;c.bevel_resolution=4;c.resolution_u=24;c.space_character=1.02;o=bpy.data.objects.new(w,c);S.collection.objects.link(o);o.data.materials.append(ML);L.append(o)
bpy.context.view_layer.update();k=3.3/max(o.dimensions.x for o in L);y=0;gap=.20
for o in L:
    o.scale=(k,k,k);bpy.context.view_layer.update();bb=[o.matrix_world@Vector(c) for c in o.bound_box];x0=min(v.x for v in bb);x1=max(v.x for v in bb);y0=min(v.y for v in bb);y1=max(v.y for v in bb);h=y1-y0
    o.location=(-1.65-x0,y-h-y0,.09*k+.0);y-=h+gap;o['x1']=-1.65+(x1-x0);o['yb']=y+gap
tot=-y-gap
for o in L:o.location.y+=tot/2
last=L[-1];r=.17;bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=r,location=(last['x1']+r+.10,last['yb']+tot/2+r,r));d=bpy.context.object;bpy.ops.object.shade_smooth();d.data.materials.append(MD)
bpy.ops.mesh.primitive_plane_add(size=60);bpy.context.object.data.materials.append(MW)
def area(loc,power,size,col=(1,1,1),sx=None):
    l=bpy.data.lights.new('l','AREA');l.energy=power;l.size=size;l.color=col
    if sx:l.shape='RECTANGLE';l.size_y=sx
    o=bpy.data.objects.new('l',l);S.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector((0,0,0))-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
if LOOK=='C':area((-1.5,7,2.2),CFG['kp'],9,CFG['key'],.5);area((5,-6,3),700,6,(.9,.95,1),.4)
else:area((-7,6,4.2),CFG['kp'],5.5,CFG['key']);area((6,-7,6),CFG['kp']*CFG['fill'],10,(.85,.9,1))
cam=bpy.data.cameras.new('c');cam.lens=85;cam.sensor_fit='VERTICAL';cam.sensor_height=36;co=bpy.data.objects.new('c',cam);S.collection.objects.link(co);S.camera=co
co.location=(.25,-5.2,19.5);co.rotation_euler=(Vector((0.,.1,0))-co.location).to_track_quat('-Z','Y').to_euler();cam.dof.use_dof=True;cam.dof.focus_distance=(co.location-Vector((0,-1.4,0))).length;cam.dof.aperture_fstop=1.6 if LOOK!='B' else 2.4
w=bpy.data.worlds.new('w');w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(0,0,0,1);S.world=w
S.render.engine='CYCLES';S.cycles.samples=SMP;S.cycles.use_denoising=True;S.render.resolution_x=1080;S.render.resolution_y=1920;S.render.resolution_percentage=PCT;S.render.threads_mode='FIXED';S.render.threads=4
try:S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
except Exception as e:print('look',e)
S.render.filepath=OUT;S.render.image_settings.file_format='PNG';bpy.ops.render.render(write_still=True);print('DONE',LOOK)
