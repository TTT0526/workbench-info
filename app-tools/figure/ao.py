import bpy
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;bpy.ops.import_scene.gltf(filepath='girl-parts.glb');S.render.engine='CYCLES';S.cycles.samples=48;S.render.threads_mode='FIXED';S.render.threads=2
w=bpy.data.worlds.new('w');S.world=w;w.light_settings.distance=.16;S.render.bake.target='VERTEX_COLORS'
for o in [o for o in S.objects if o.type=='MESH']:
    a=o.data.color_attributes.new('AO','FLOAT_COLOR','POINT');o.data.color_attributes.active_color=a;bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;bpy.ops.object.bake(type='AO',target='VERTEX_COLORS')
    for d in a.data:v=d.color[0];v=.52+.48*min(1,v*1.12)**.8;t=(v**.75,v,v**1.06);d.color=(min(1,t[0]),t[1],t[2],1)
bpy.ops.export_scene.gltf(filepath='girl-ao.glb',export_format='GLB',export_vertex_color='ACTIVE',export_image_format='AUTO',export_apply=False);print('AO好')
