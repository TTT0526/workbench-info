from kit import *
MO=(.42,.60,1.)
wood=mat('wood',lin('5A3A28'),.42);vary(wood,lin('3E2619'),lin('7A5237'),6,(1,9,9));bump(wood,30,.25,stretch=(1,8,8))
floor=mat('floor',lin('6B4630'),.32);vary(floor,lin('4A2E1F'),lin('80563A'),5,(1.2,12,1));bump(floor,18,.2,stretch=(1,10,1))
wall=mat('wall',lin('3F6377'),.85);bump(wall,60,.15)
white=mat('white',lin('D9D3C6'),.55)
for k in range(26):box(f'fl{k}',((k%2)*.37-.2,-3.1+k*.18,-.015),(9,.176,.03),floor,.004)
# back wall with window opening
Y=1.32
for c,s in(((-3.05,Y,1.4),(4.3,.1,2.8)),((3.35,Y,1.4),(4.1,.1,2.8)),((.2,Y,.45),(2.2,.1,.9)),((.2,Y,2.6),(2.2,.1,.5))):box('w',c,s,wall,0)
for x in(-.9,.2,1.3):box('wf',(x,Y-.01,1.62),(.05,.13,1.48),white)
for z in(.9,1.62,2.35):box('wf',(.2,Y-.013,z),(2.27,.15,.056),white)
box('sill',(.2,Y-.1,.88),(2.45,.2,.04),white)
box('skirt',(0,Y-.06,.06),(9,.03,.12),white)
box('rw',(2.75,0,1.4),(.1,6,2.8),wall,0);box('lw',(-2.6,0,1.4),(.1,6,2.8),wall,0)
# bed: x -1.05..1.05, y 0..1.0
sheet=mat('sheet',lin('CFC7B8'),.8);bump(sheet,14,.35)
m=box('matt',(0,.5,.45),(2.02,1.0,.2),sheet,.05)
for x in(-1.06,1.06):
    for y in(.03,.97):
        box('leg',(x,y,.22),(.075,.075,.46),wood,.015)
box('rail',(0,.01,.36),(2.1,.035,.09),wood,.01);box('railb',(0,.99,.36),(2.1,.035,.09),wood,.01)
box('head',(-1.09,.5,.62),(.05,1.06,.62),wood,.03);box('foot',(1.09,.5,.45),(.05,1.06,.32),wood,.03)
# pillow
bpy.ops.mesh.primitive_cube_add(size=1);pl=bpy.context.object;pl.scale=(.42,.62,.15);pl.location=(-.8,.5,.61);pl.rotation_euler=(0,-.12,0);sb=pl.modifiers.new('s','SUBSURF');sb.levels=sb.render_levels=4;pl.data.materials.append(sheet)
for p in pl.data.polygons:p.use_smooth=True
# toys: alphabet-less blocks + rocket-free stack
for i,(x,y,s,c,r) in enumerate([(-1.35,-.55,.11,'C4503A',.3),(-1.22,-.62,.09,'E0A93B',.9),(-1.33,-.56,.085,'4C8C8A',.5)]):
    box('toy',(x,y,(s/2 if i<2 else .11+.0425)),(s,s,s),mat('t%d'%i,lin(c),.45),.01,(0,0,r))
rug=mat('rug',lin('8C3F3A'),.95);bump(rug,220,.8)
bpy.ops.mesh.primitive_cylinder_add(vertices=96,radius=.75,depth=.022,location=(.35,-1.05,.011));bpy.context.object.data.materials.append(rug)
# closet on right wall
door=mat('door',lin('B9A98F'),.5);dark=mat('void',(.002,.002,.004),1.)
box('cb',(2.68,-.9,1.05),(.06,1.1,2.1),dark,0)
for y,s in((-1.47,(.1,.08,2.2)),(-.33,(.1,.08,2.2))):box('cf',(2.62,y,1.1),s,white,.01)
box('ct',(2.62,-.9,2.22),(.1,1.22,.08),white,.01)
hinge=bpy.data.objects.new('hinge',None);COL.objects.link(hinge);hinge.location=(2.6,-.37,0)
def panel(c,s,m):
    o=box('dp',c,s,m,.006);o.parent=hinge
panel((0,-.53,1.08),(.03,1.04,2.12),door)
for z0,z1 in((.18,1.0),(1.1,2.0)):
    for q in range(int((z1-z0)/.062)):
        o=box('sl',(-.022,-.53,z0+q*.062),(.012,.78,.05),door,.003,(0,.45,0));o.parent=hinge
bpy.ops.mesh.primitive_uv_sphere_add(radius=.028,location=(-.05,-.97,1.02));kn=bpy.context.object;kn.parent=hinge;kn.data.materials.append(mat('kn',lin('C8963E'),.25,Metallic=1.))
# lights
moon=bpy.data.lights.new('moon','SUN');moon.energy=5.2;moon.angle=.018;moon.color=MO;mo=bpy.data.objects.new('moon',moon);mo.rotation_euler=(Vector((-.32,-1.,-.98))).to_track_quat('-Z','Y').to_euler();COL.objects.link(mo)
S.world=bpy.data.worlds.new('w');bg=S.world.node_tree.nodes['Background'];bg.inputs[0].default_value=(.10,.20,.48,1);bg.inputs[1].default_value=.55
fill=area((-.6,-3.2,2.4),(0,.2,.4),2.6,7,(.35,.52,1.))
warm=area((-2.3,-1.5,.35),(-1.,-.3,.1),.18,3.2,(1.,.48,.16))
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam'));COL.objects.link(cam);S.camera=cam;cam.data.dof.use_dof=True;cam.data.sensor_fit='VERTICAL';cam.data.sensor_height=36
r=S.render;r.engine='CYCLES';c=S.cycles;c.use_denoising=True;c.max_bounces=5;c.diffuse_bounces=2;c.glossy_bounces=2;c.transparent_max_bounces=8;c.caustics_reflective=False;c.caustics_refractive=False;c.sample_clamp_indirect=3;c.sample_clamp_direct=12
r.resolution_x=1080;r.resolution_y=1920;r.use_persistent_data=True;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.9
r.image_settings.file_format='PNG'
