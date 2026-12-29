# second round of premium looks. python3 look2.py D|E|F out.png pct samples
import bpy,sys,math,os
from mathutils import Vector,Matrix
LOOK,OUT,PCT,SMP=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);F='/tmp/claude-0/s/567922471561/scratchpad/ten/fonts/'
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
def mat(n,c,r,metal=0,coat=0,bump=0,sheen=0,aniso=0):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=metal
    if coat:b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.05
    if sheen:b.inputs['Sheen Weight'].default_value=sheen;b.inputs['Sheen Roughness'].default_value=.4
    if aniso:b.inputs['Anisotropic'].default_value=aniso
    if bump:
        t=m.node_tree.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=bump[0];t.inputs['Detail'].default_value=9;bp=m.node_tree.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump[1];bp.inputs['Distance'].default_value=.02
        m.node_tree.links.new(t.outputs['Fac'],bp.inputs['Height']);m.node_tree.links.new(bp.outputs['Normal'],b.inputs['Normal'])
    return m
def stone(n,c0,c1,r):                                   # dark stone with faint veins
    m=bpy.data.materials.new(n);m.use_nodes=True;T=m.node_tree;b=T.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=r
    tc=T.nodes.new('ShaderNodeTexCoord');nz=T.nodes.new('ShaderNodeTexNoise');T.links.new(tc.outputs['Object'],nz.inputs['Vector']);nz.inputs['Scale'].default_value=.32;nz.inputs['Detail'].default_value=12;nz.inputs['Roughness'].default_value=.62;nz.inputs['Distortion'].default_value=1.1
    rp=T.nodes.new('ShaderNodeValToRGB');e=rp.color_ramp.elements;e[0].position=.47;e[0].color=(*c0,1);e[1].position=.53;e[1].color=(*c1,1);n2=rp.color_ramp.elements.new(.59);n2.color=(*c0,1)
    T.links.new(nz.outputs['Fac'],rp.inputs['Fac']);T.links.new(rp.outputs['Color'],b.inputs['Base Color']);return m
def area(loc,power,size,col=(1,1,1),sy=None,tgt=(0,0,0)):
    l=bpy.data.lights.new('l','AREA');l.energy=power;l.size=size;l.color=col
    if sy:l.shape='RECTANGLE';l.size_y=sy
    o=bpy.data.objects.new('l',l);S.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
def box(x0,x1,y0,y1,z,m=None):
    bpy.ops.mesh.primitive_plane_add(size=1,location=((x0+x1)/2,(y0+y1)/2,z));o=bpy.context.object;o.scale=(x1-x0,y1-y0,1);return o
CFG={'D':('DMSerifDisplay-Regular.ttf',.24),'E':('Cinzel-800.ttf',.2),'F':('Bodoni-700.ttf',.26)}[LOOK];fnt=bpy.data.fonts.load(F+CFG[0]);L=[]
for w in('TRY','NOT','TO','NOD'):
    c=bpy.data.curves.new(w,'FONT');c.body=w;c.font=fnt;c.extrude=.09;c.bevel_depth=.014 if LOOK!='F' else .03;c.bevel_resolution=5;c.resolution_u=24;c.space_character=1.04;o=bpy.data.objects.new(w,c);S.collection.objects.link(o);L.append(o)
bpy.context.view_layer.update();k=3.3/max(o.dimensions.x for o in L);y=0;gap=CFG[1]
for o in L:
    o.scale=(k,k,k);bpy.context.view_layer.update();bb=[o.matrix_world@Vector(c) for c in o.bound_box];x0=min(v.x for v in bb);x1=max(v.x for v in bb);y0=min(v.y for v in bb);y1=max(v.y for v in bb);h=y1-y0
    o.location=(-1.65-x0,y-h-y0,.09*k);y-=h+gap;o['x1']=-1.65+(x1-x0);o['yb']=y+gap
tot=-y-gap
for o in L:o.location.y+=tot/2
last=L[-1];r=.17;bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=r,location=(last['x1']+r+.12,last['yb']+tot/2+r,r));BALL=bpy.context.object;bpy.ops.object.shade_smooth()
w=bpy.data.worlds.new('w');w.use_nodes=True;bgn=w.node_tree.nodes['Background'];bgn.inputs[0].default_value=(0,0,0,1);S.world=w
if LOOK=='D':                                           # afternoon sun through a window on warm plaster
    MW=mat('wall',(.60,.50,.40),.92,bump=(150,.22));ML=mat('let',(.66,.56,.46),.85,bump=(240,.12));BALL.data.materials.append(mat('dot',(.33,.02,.015),.18,coat=1))
    bpy.ops.mesh.primitive_plane_add(size=80);bpy.context.object.data.materials.append(MW)
    for o in L:o.data.materials.append(ML)
    sun=bpy.data.lights.new('s','SUN');sun.energy=6.5;sun.angle=math.radians(1.6);sun.color=(1.,.80,.58);so=bpy.data.objects.new('s',sun);S.collection.objects.link(so);d=Vector((.62,-.38,-.69)).normalized();so.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
    Z=9.;off=Vector((-d.x/d.z*Z*-1,-d.y/d.z*Z*-1,0));off=Vector((d.x/-d.z*Z,d.y/-d.z*Z,0));cx,cy=-off.x+.15,-off.y-.2;W2,H2,b=1.75,2.9,.11;big=40
    P=[(-big,cx-W2,-big,big),(cx+W2,big,-big,big),(cx-W2,cx+W2,cy+H2,big),(cx-W2,cx+W2,-big,cy-H2),(cx-b/2,cx+b/2,cy-H2,cy+H2)]+[(cx-W2,cx+W2,cy+q-b/2,cy+q+b/2) for q in(-.97,.97)]
    for p in P:o=box(*p,Z);o.visible_camera=False
    area((5,-7,7),700,14,(.80,.74,.78));bgn.inputs[0].default_value=(.03,.027,.027,1)
elif LOOK=='E':                                         # carved into dark stone, the cut filled with gold
    MW=stone('wall',(.014,.022,.020),(.075,.10,.09),.32);MG=mat('gold',(1.,.72,.30),.34,metal=1);BALL.data.materials.append(mat('ball',(1.,.74,.32),.16,metal=1))
    bpy.ops.object.select_all(action='DESELECT')
    for o in L:o.select_set(True)
    bpy.context.view_layer.objects.active=L[0];bpy.ops.object.convert(target='CURVE');bpy.ops.object.join();o=bpy.context.object;c=o.data;inv=o.matrix_world.inverted()
    sp=c.splines.new('POLY');sp.points.add(3)
    for p,q in zip(sp.points,((-30,-30),(30,-30),(30,30),(-30,30))):v=inv@Vector((q[0],q[1],0));p.co=(v.x,v.y,0,1)
    sp.use_cyclic_u=True;c.dimensions='2D';c.fill_mode='BOTH';c.extrude=.07/k;c.bevel_depth=.006/k;c.bevel_resolution=3;o.location.z=-.076;c.materials.clear();c.materials.append(MW)
    bpy.ops.mesh.primitive_plane_add(size=70,location=(0,0,-.125));bpy.context.object.data.materials.append(MG)
    area((-6,5.5,3.4),2600,5,(1.,.90,.76));area((4,-8,9),420,12,(.8,.9,1.));area((0,9,2.6),700,10,(1,.95,.9),.8);bgn.inputs[0].default_value=(.01,.012,.013,1)
else:                                                   # brushed brass on deep emerald
    MW=mat('wall',(.010,.060,.042),.62,sheen=.6,bump=(420,.06));ML=mat('brass',(.93,.66,.30),.30,metal=1,aniso=.5);BALL.data.materials.append(mat('pearl',(.86,.82,.74),.20,coat=1))
    bpy.ops.mesh.primitive_plane_add(size=80);bpy.context.object.data.materials.append(MW)
    for o in L:o.data.materials.append(ML)
    area((-6.5,6,4.5),2600,6,(1.,.93,.84));area((5,-7,8),420,12,(.85,.92,1.));area((0,2,14),900,16,(1,.97,.92));bgn.inputs[0].default_value=(.03,.032,.03,1)
cam=bpy.data.cameras.new('c');cam.lens=85;cam.sensor_fit='VERTICAL';cam.sensor_height=36;co=bpy.data.objects.new('c',cam);S.collection.objects.link(co);S.camera=co
co.location=(.45,-5.2,20.5);co.rotation_euler=(Vector((.2,.1,0))-co.location).to_track_quat('-Z','Y').to_euler();cam.dof.use_dof=True;cam.dof.focus_distance=(co.location-Vector((0,-1.4,0))).length;cam.dof.aperture_fstop=1.8
S.render.engine='CYCLES';S.cycles.samples=SMP;S.cycles.use_denoising=True;S.render.resolution_x=1080;S.render.resolution_y=1920;S.render.resolution_percentage=PCT;S.render.threads_mode='FIXED';S.render.threads=4
try:S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
except Exception as e:print('look',e)
S.render.filepath=OUT;S.render.image_settings.file_format='PNG';bpy.ops.render.render(write_still=True);print('DONE',LOOK)
