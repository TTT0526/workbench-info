import bpy,math,sys,time
from mathutils import Vector
t0=time.time();bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;bpy.ops.import_scene.gltf(filepath='girl-parts.glb');obs=[o for o in S.objects if o.type=='MESH']
root=bpy.data.objects.new('root',None);S.collection.objects.link(root)
img=[i for i in bpy.data.images if i.size[0]>1000][0]
def mat(nm,rough,sss=0,spec=.5,coat=0,sheen=0,bump=0,scale=300,aniso=0,sat=1.,val=1.):
    m=bpy.data.materials.new(nm);m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];t=N.new('ShaderNodeTexImage');t.image=img;h=N.new('ShaderNodeHueSaturation');h.inputs['Saturation'].default_value=sat;h.inputs['Value'].default_value=val;L.new(t.outputs['Color'],h.inputs['Color']);L.new(h.outputs['Color'],b.inputs['Base Color'])
    g=N.new('ShaderNodeMath');g.operation='GREATER_THAN';g.inputs[1].default_value=.5;L.new(t.outputs['Alpha'],g.inputs[0]);L.new(g.outputs[0],b.inputs['Alpha']);I=b.inputs;I['Roughness'].default_value=rough;I['Specular IOR Level'].default_value=spec;I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=.08;I['Sheen Weight'].default_value=sheen;I['Anisotropic'].default_value=aniso
    if sss:I['Subsurface Weight'].default_value=sss;I['Subsurface Radius'].default_value=(1,.35,.2);I['Subsurface Scale'].default_value=.035
    if bump:
        w=N.new('ShaderNodeTexNoise');w.inputs['Scale'].default_value=scale;w.inputs['Detail'].default_value=2;c=N.new('ShaderNodeTexCoord');L.new(c.outputs['Object'],w.inputs['Vector']);bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.004;L.new(w.outputs['Fac'],bp.inputs['Height']);L.new(bp.outputs['Normal'],I['Normal'])
    return m
SK=mat('skin',.5,.35,.35,sat=1.16);HA=mat('hair',.72,0,.1,0,sat=.95,val=.98)
N_=HA.node_tree.nodes;t_=[n for n in N_ if n.type=='TEX_IMAGE'][0];bp=N_.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.55;bp.inputs['Distance'].default_value=.02;HA.node_tree.links.new(t_.outputs['Color'],bp.inputs['Height']);HA.node_tree.links.new(bp.outputs['Normal'],N_['Principled BSDF'].inputs['Normal'])
HA;CL=mat('cloth',.85,0,.2,0,.25,.18,260);SH=mat('shoe',.18,0,.6,.8);BW=mat('bow',.6,0,.3,0,.4,.12,200)
for o in obs:
    n=o.name;m=SK if n.startswith(('head','arm','leg','hand','ear')) else HA if n.startswith(('hair','bangs','tail')) else SH if n.startswith('shoe') else BW if n.startswith(('bow','scarf')) else CL;o.data.materials.clear();o.data.materials.append(m);o.parent=root
    for p in o.data.polygons:p.use_smooth=True
_p=[(-14,0)]+[(3+3*math.sin(k/16*math.pi/2),3-3*math.cos(k/16*math.pi/2)) for k in range(17)]+[(6,22)];f=bpy.data.meshes.new('fl');f.from_pydata([(x,y,z) for y,z in _p for x in(-24,24)],[],[(2*k,2*k+1,2*k+3,2*k+2) for k in range(len(_p)-1)]);[setattr(p,'use_smooth',True) for p in f.polygons];fo=bpy.data.objects.new('fl',f);S.collection.objects.link(fo);fm=bpy.data.materials.new('fl');fm.use_nodes=True;fm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.20,.235,.29,1);fm.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.6;f.materials.append(fm)
def area(p,s,e,c=(1,1,1)):l=bpy.data.lights.new('a','AREA');l.size=s;l.energy=e;l.color=c;o=bpy.data.objects.new('a',l);o.location=p;o.rotation_euler=(Vector((0,0,1.1))-Vector(p)).to_track_quat('-Z','Y').to_euler();S.collection.objects.link(o)
area((-2.4,-3.6,3.9),2.8,330,(1,.95,.88));area((3.2,-2.8,1.6),3,70,(.88,.93,1));area((2.4,3.0,3.0),1.4,230,(1,.90,.84));area((-2.6,2.8,2.4),1.2,130,(.85,.92,1))
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.62,.66,.74,1);w.node_tree.nodes['Background'].inputs[1].default_value=.32
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co;c.lens=112
S.render.engine='CYCLES';S.cycles.samples=int(sys.argv[2]);S.cycles.use_denoising=True;S.cycles.max_bounces=5;S.render.threads_mode='FIXED';S.render.threads=4;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.35;S.render.resolution_x=620;S.render.resolution_y=800
import json
for k,(a,y,d) in enumerate(json.loads(sys.argv[1])):
    root.rotation_euler[2]=a;co.location=(0,-d,y+.12);co.rotation_euler=(Vector((0,0,y))-co.location).to_track_quat('-Z','Y').to_euler();c.dof.use_dof=True;c.dof.focus_distance=d-.35;c.dof.aperture_fstop=4 if d>4 else 5.6;S.render.filepath=f'/tmp/claude-0/s/509460639225/scratchpad/i3d/cy{k}.png';bpy.ops.render.render(write_still=True);print('张',k,round(time.time()-t0),flush=True)
