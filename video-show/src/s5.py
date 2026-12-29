# ORDER (beats 16-20): wood type blocks, scrambled, sorting themselves with one swap per kick.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
G0,G1=331,386;S=reset();setup(S);world((.8,.85,1.),.08);setm(plane(80),M('linen',(.025,.045,.10),.95,bump=(260,.35),sheen=.4))
area((-6,2.5,6.5),(0,0,0),3000,4.5,(1.,.92,.80));area((6,-5,5),(0,0,0),220,9,(.8,.88,1.))
def wood():
    m=bpy.data.materials.new('wood');m.use_nodes=True;T=m.node_tree;b=T.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.5
    tc=T.nodes.new('ShaderNodeTexCoord');mp=T.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1.2,7,7);wv=T.nodes.new('ShaderNodeTexNoise');wv.inputs['Scale'].default_value=3.2;wv.inputs['Detail'].default_value=6;wv.inputs['Distortion'].default_value=.8
    rp=T.nodes.new('ShaderNodeValToRGB');e=rp.color_ramp.elements;e[0].position=.36;e[0].color=(.30,.15,.06,1);e[1].position=.66;e[1].color=(.62,.38,.18,1)
    T.links.new(tc.outputs['Object'],mp.inputs[0]);T.links.new(mp.outputs[0],wv.inputs['Vector']);T.links.new(wv.outputs['Fac'],rp.inputs['Fac']);T.links.new(rp.outputs['Color'],b.inputs['Base Color'])
    bp=T.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.12;T.links.new(wv.outputs['Fac'],bp.inputs['Height']);T.links.new(bp.outputs['Normal'],b.inputs['Normal']);return m
WD=wood();INK=M('ink',(.035,.02,.012),.42);PIT=1.2;BH=.55;START='DEROR';BL=[]
for i,ch in enumerate(START):
    bpy.ops.mesh.primitive_cube_add(size=1);c=bpy.context.object;c.scale=(1.,1.,BH);bpy.ops.object.transform_apply(scale=True);c.data.transform(Matrix.Translation((0,0,BH/2)));m=c.modifiers.new('b','BEVEL');m.width=.045;m.segments=3;setm(c,WD);only(c);bpy.ops.object.shade_smooth()
    t=text(ch,'DMSerifDisplay-Regular.ttf',.62,.04,.006);place(t,(.5,.5,0),(0,0,BH));setm(t,INK);t.parent=c;c.location=((i-2)*PIT,0,0);BL.append(c)
SW=[(17,2,3),(18,1,4),(18.75,0,2),(19.5,3,4)];slot=list(range(5));PATH={i:[] for i in range(5)}   # per block: (t, from slot, to slot, high?)
for t,a,b_ in SW:
    ia,ib=slot.index(a),slot.index(b_);PATH[ia].append((t,a,b_,True));PATH[ib].append((t,b_,a,False));slot[ia],slot[ib]=b_,a
R=.2;B=redball(R);BX=2*PIT+.5+R+.22;cam=camera(60);D=.36
CW=7.0;cloth=quad(-CW/2,-CW*.375,CW/2,CW*.375);pm,ptx=pipmat(emit=.75,rough=.7);setm(cloth,pm);E0=Vector((.3,0,.006+CW*60/36));TG0=Vector((.3,1e-3,0))
for g in range(G0-6,G1+24):
    b=g/SPB-8
    for i,c in enumerate(BL):
        x=(i-2)*PIT;y=z=rz=0.
        for t,a,b_,hi in PATH[i]:
            u=(b-(t-D))/D
            if u>=1:x=(b_-2)*PIT;z=.07*hop((b-t)/.22)
            elif u>0:e=sm(u);x=((a-2)+(b_-a)*e)*PIT;z=(1.15 if hi else .12)*hop(u);y=(0. if hi else -.95)*hop(u);rz=(2*pi*e if hi else 0.)
        y+=-9.5*(1-eo((b-16.03-.035*i)/.42));z+=.16*hop((b-16.57-.02*i)/.3);c.location=(x,y,z);c.rotation_euler=(0,0,rz);key(c,g,'location','rotation_euler')
    B.location=(BX,-.3-9.5*(1-eo((b-16.2)/.42)),R+.16*hop((b-16.6)/.3)+.5*sum(hop((b-(t-.4))/.4) for t,_,_ in SW)+3.*cl((b-19.72)/.28)**2);key(B,g,'location')
    u=sm((b-16)/4);v=sm((b-16.0)/.7);camblend(cam,E0,QDOWN,orbit((.3,0,.3),11.8-.5*u,9-18*u,57),(.3,0,.3),v);key(cam,g)
    cloth.location=(.3+17*cl((b-16.55)/.27)**2,0,.006);key(cloth,g,'location')
print('BUILT s5',round(time.time()-T0,1),flush=True);render(S,G0,G1,lambda g:pipset(ptx,'weave',g),tag='order',mpost=20)
