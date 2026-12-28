# FOLLOW THE CIRCLE - every object modelled in code. usage: python circle.py out_dir pct samples f0 f1 step [GPU]   (or blender -b -P circle.py -- ...)
import bpy,math,sys,os,random,time
from math import sin,cos,pi,tau,radians as rad
from mathutils import Vector
A=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
FPS=30;B=15;N=720
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;R=random.Random(4)
def lin(h):
    c=[int(h[i:i+2],16)/255 for i in(0,2,4)];return tuple(((x+.055)/1.055)**2.4 if x>.04 else x/12.92 for x in c)+(1,)
_m={}
def mat(h,rough=.45,metal=0,coat=0,emit=0,sss=0,trans=0):
    k=(h,rough,metal,coat,emit,sss,trans)
    if k in _m:return _m[k]
    m=bpy.data.materials.new(h);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];I=b.inputs;I['Base Color'].default_value=lin(h);I['Roughness'].default_value=rough;I['Metallic'].default_value=metal;I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=.08
    if emit:I['Emission Color'].default_value=lin(h);I['Emission Strength'].default_value=emit
    if sss:I['Subsurface Weight'].default_value=sss;I['Subsurface Radius'].default_value=(.12,.06,.03)
    if trans:I['Transmission Weight'].default_value=trans
    _m[k]=m;return m
def swirl(c1,c2,arms=2,twist=5.5,rough=.12,sharp=.18,soft=1.0):
    m=mat(c1,rough,0,.6).copy();t=m.node_tree;n=t.nodes;L=t.links.new;b=n['Principled BSDF']
    g=n.new('ShaderNodeTexCoord');s=n.new('ShaderNodeSeparateXYZ');L(g.outputs['Object'],s.inputs[0])
    def M(op,a,b_=None):
        q=n.new('ShaderNodeMath');q.operation=op
        for i,v in enumerate((a,b_)):
            if v is None:continue
            if isinstance(v,(int,float)):q.inputs[i].default_value=v
            else:L(v,q.inputs[i])
        return q.outputs[0]
    x,y=s.outputs[0],s.outputs[1];r=M('SQRT',M('ADD',M('MULTIPLY',x,x),M('MULTIPLY',y,y)));a=M('ARCTAN2',y,x)
    ns=n.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=2.4;ns.inputs['Detail'].default_value=5;L(g.outputs['Object'],ns.inputs['Vector'])
    ph=M('ADD',M('ADD',M('MULTIPLY',a,arms),M('MULTIPLY',M('LOGARITHM',M('ADD',r,.04),2.718),twist)),M('MULTIPLY',ns.outputs[0],2.6))
    v=M('MULTIPLY',M('ADD',M('SINE',ph),1),.5);v=M('MULTIPLY',v,M('MINIMUM',1,M('POWER',M('DIVIDE',r,.13),3)));v=M('MULTIPLY',v,M('SUBTRACT',1,M('POWER',M('MULTIPLY',r,soft),4)))
    cr=n.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.5-sharp;cr.color_ramp.elements[1].position=.5+sharp;cr.color_ramp.elements[0].color=lin(c1);cr.color_ramp.elements[1].color=lin(c2);L(v,cr.inputs[0]);L(cr.outputs[0],b.inputs['Base Color']);return m
# ---- geometry
class O:pass
OB={};cur=None
def reg(o,m=None,p=None,smooth=True):
    for c in list(o.users_collection):c.objects.unlink(o)
    cur.col.objects.link(o);o.parent=p or cur.rot
    if m and hasattr(o.data,'materials'):o.data.materials.clear();o.data.materials.append(m)
    if smooth and o.type=='MESH':
        for q in o.data.polygons:q.use_smooth=True
    return o
def mesh(V,F,m,p=None,smooth=True):
    d=bpy.data.meshes.new('m');d.from_pydata(V,[],F);d.update();o=bpy.data.objects.new('m',d);reg(o,m,p,smooth);return o
def lathe(P,m,n=128,p=None,a0=0,a1=tau,smooth=True):
    full=abs(a1-a0-tau)<1e-6;k=n if full else n+1;V=[(r*cos(a0+(a1-a0)*i/n),r*sin(a0+(a1-a0)*i/n),z) for i in range(k) for r,z in P];q=len(P);F=[(i*q+j,((i+1)%k)*q+j,((i+1)%k)*q+j+1,i*q+j+1) for i in range(n) for j in range(q-1)]
    if not full:F+= [tuple(range(q))[::-1],tuple(range(n*q,n*q+q))]
    o=mesh(V,F,m,p,smooth);e=o.modifiers.new('e','EDGE_SPLIT');e.split_angle=rad(38);return o
def disc(r,z,h,m,bev=.02,**k):return lathe([(0,z+h),(r-bev,z+h),(r-bev*.3,z+h-bev*.3),(r,z+h-bev),(r,z),(0,z)],m,**k)
def ring(r,t,z,m,**k):return lathe([(r+t*cos(a),z+t*sin(a)) for a in [tau*i/24 for i in range(25)]],m,**k)
def box(x,y,z,sx,sy,sz,m,rz=0,bev=.02,p=None):
    bpy.ops.mesh.primitive_cube_add(size=1);o=bpy.context.object;o.scale=(sx,sy,sz);o.location=(x,y,z);o.rotation_euler=(0,0,rz);bpy.ops.object.transform_apply(location=False,rotation=False);b=o.modifiers.new('b','BEVEL');b.width=min(bev,sx*.45,sy*.45,sz*.45);b.segments=3;return reg(o,m,p,False)
def pol(r,a,z,sx,sy,sz,m,**k):return box(r*cos(a),r*sin(a),z,sx,sy,sz,m,rz=a,**k)
def ball(x,y,z,r,m,sc=(1,1,1),p=None,rz=0):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,segments=32,ring_count=16);o=bpy.context.object;o.location=(x,y,z);o.scale=sc;o.rotation_euler=(0,0,rz);return reg(o,m,p)
def text(s,x,y,z,sz,m,p=None):
    c=bpy.data.curves.new('t','FONT');c.body=s;c.size=sz;c.align_x='CENTER';c.align_y='CENTER';c.extrude=.006;o=bpy.data.objects.new('t',c);o.location=(x,y,z);return reg(o,m,p,False)
def blob(rf,z,h,m,n=160,p=None,e=.35):   # organic flat shape with rounded edge
    V=[(0,0,z+h)];K=8
    for j in range(1,K+1):
        u=j/K;f=1-(1-u)**1.7 if u<1 else 1;zz=z+h*(1-u**(1/e*1.2))
        V+=[(rf(tau*i/n)*f*cos(tau*i/n),rf(tau*i/n)*f*sin(tau*i/n),zz) for i in range(n)]
    F=[(0,1+i,1+(i+1)%n) for i in range(n)]+[(1+(j-1)*n+i,1+j*n+i,1+j*n+(i+1)%n,1+(j-1)*n+(i+1)%n) for j in range(1,K) for i in range(n)];return mesh(V,F,m,p)
def start(name,bg,floor=True):
    global cur;cur=O();cur.name=name;cur.bg=bg;cur.i=len(OB);cur.x=cur.i*30.;OB[name]=cur
    cur.col=bpy.data.collections.new(name);S.collection.children.link(cur.col);cur.env=bpy.data.collections.new(name+'_e');S.collection.children.link(cur.env)
    cur.base=bpy.data.objects.new(name+'_b',None);cur.col.objects.link(cur.base);cur.rot=bpy.data.objects.new(name+'_r',None);cur.col.objects.link(cur.rot);cur.rot.parent=cur.base
    e=O();e.col=cur.env;e.rot=None;me=cur;cur=e
    if floor:o=mesh([(-13,-13,0),(13,-13,0),(13,13,0),(-13,13,0)],[(0,1,2,3)],mat(bg,.75),None,False);o.location=(me.x,0,-.0);me.floor=o
    for loc,sz,en,col in(((-3.2,3.6,5.2),2.6,430,'fff1dd'),((4.2,-1.5,4.5),4.0,95,'cfe0ff'),((0,-5,3.0),3,60,'ffd9c0')):
        l=bpy.data.lights.new('l','AREA');l.size=sz;l.energy=en;l.color=lin(col)[:3];o=bpy.data.objects.new('l',l);o.location=(me.x+loc[0],loc[1],loc[2]);o.rotation_euler=(Vector((0,0,0))-Vector(loc)).to_track_quat('-Z','Y').to_euler();me.env.objects.link(o);
        me.lights=getattr(me,'lights',[])+[l]
    cur=me;me.base.location=(me.x,0,0);return me
steel=lambda:mat('c9ccd2',.22,1);black=lambda:mat('121214',.35,0,.3)
# ================= objects (every circle has radius 1.0)
o=start('clock','ff6b57')
disc(.98,.0,.30,mat('e7352b',.25,0,1));lathe([(.86,.28),(.86,.36),(.90,.42),(.96,.42),(1.0,.36),(1.0,.0)],mat('e7352b',.22,0,1));disc(.875,.28,.03,mat('fff6e6',.6))
for i in range(60):pol(.81,tau*i/60,.312,.05 if i%5 else .085,.010 if i%5 else .024,.006,mat('2a2a33',.5),bev=.002)
for i in range(1,13):a=pi/2-tau*i/12;text(str(i),.64*cos(a),.64*sin(a),.316,.19,mat('2a2a33',.5))
def hand(L,w,z,m,back=.12):
    e=bpy.data.objects.new('h',None);reg(e);box(0,(L-back)/2,z,w,L+back,.014,m,bev=.006,p=e);return e
hh=hand(.40,.05,.335,mat('2a2a33',.4));mh=hand(.62,.036,.352,mat('2a2a33',.4));sh=hand(.70,.014,.368,mat('e7352b',.4),.2);disc(.055,.33,.06,mat('141418',.3,0,.5),.012)
bells=bpy.data.objects.new('bl',None);reg(bells)
for s in(-1,1):
    q=ball(s*.62,1.06,.16,.34,mat('ffc23d',.2,1),(1,.62,.8),p=bells,rz=-s*.52);box(s*.72,-1.0,.12,.11,.34,.12,mat('e7352b',.25,0,1),rz=s*.5,p=o.rot)
ham=bpy.data.objects.new('hm',None);reg(ham);box(0,1.10,.2,.05,.30,.05,steel(),p=ham);ball(0,1.28,.2,.085,steel(),p=ham)
o=start('coffee','f3dcc0')
lathe([(0,.02),(1.42,.02),(1.5,.05),(1.55,.12),(1.5,.13),(1.35,.09),(.8,.06),(0,.06)],mat('2f6f73',.18,0,1),p=o.base);lathe([(.70,.06),(.86,.3),(1.0,.72),(.985,.75),(.95,.74),(.92,.66)],mat('2f6f73',.15,0,1));disc(.945,.55,.09,swirl('2b1206','e9c79a',2,5.0,soft=1.04),.002)
box(1.18,0,.45,.5,.13,.34,mat('2f6f73',.15,0,1),bev=.06)
o=start('pan','ffc53a')
disc(.98,.0,.05,black());lathe([(.84,.05),(.90,.10),(.96,.24),(1.0,.25),(1.0,.21),(.94,.03),(.84,.0)],black());disc(.86,.045,.012,mat('17171a',.28,0,.6));box(0,-1.62,.2,.2,1.3,.09,black(),bev=.045);disc(.07,.18,.07,steel(),p=None).location=(0,-1.08,0)
egg=bpy.data.objects.new('eg',None);reg(egg);blob(lambda a:.60+.05*sin(3*a+1)+.035*sin(5*a)+.02*sin(8*a+2),.06,.06,mat('fffaf0',.22,0,.6,0,.25),p=egg);blob(lambda a:.62+.05*sin(3*a+1)+.035*sin(5*a)+.02*sin(8*a+2),.057,.02,mat('d99a4a',.4),p=egg);ball(0,0,.10,.235,mat('ff9a0a',.12,0,1,0,.2),(1,1,.55),p=egg)
o=start('wheel','3b4150')
lathe([(.70,.0),(.70,.30),(.74,.38),(.86,.42),(.95,.38),(1.0,.28),(1.0,.0)],mat('17181b',.75))
for i in range(48):pol(.975,tau*i/48,.27,.06,.055,.16,mat('0f1012',.8),bev=.01)
lathe([(.70,.36),(.66,.38),(.62,.30),(.60,.16)],mat('dfe3ea',.12,1));disc(.62,.0,.12,mat('24262c',.4,.6));disc(.40,.12,.03,mat('8f949c',.3,1))
for i in range(5):
    a=tau*i/5
    for s in(-.13,.13):pol(.38,a+s,.27,.54,.075,.09,mat('e8ebf0',.14,1),bev=.025)
disc(.15,.20,.16,mat('e8ebf0',.14,1),.03);disc(.075,.35,.02,mat('ff3b2f',.2,0,1))
for i in range(5):disc(.026,.34,.03,mat('5a5e66',.3,1),.006,n=6).location=(.105*cos(tau*i/5+.6),.105*sin(tau*i/5+.6),0)
stripes=bpy.data.objects.new('st',None);reg(stripes,p=o.base)
for i in range(16):
    for y in(-2.05,2.05):box(-20+i*2.6,y,.005,1.3,.13,.01,mat('f5f2e6',.7),bev=.001,p=stripes)
o=start('light','1c2a5e')
box(0,0,.16,2.75,8.05,.32,mat('15161a',.4,0,.4),bev=.3,p=o.base);lamps=[]
for y,c in((2.6,'ff2a1f'),(0,'ffb400'),(-2.6,'18e06a')):
    q=lathe([(1.0,.32),(1.03,.5),(.99,.5),(.96,.33)],black(),p=o.base);q.location=(0,y,0)
    m=mat(c,.2,0,1,.001).copy();q=lathe([(.96*sin(a),.30+.16*cos(a)) for a in [pi/2*i/12 for i in range(13)]],m,p=o.base);q.location=(0,y,0);lamps.append(m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'])
    for r in(.3,.55,.8):q=ring(r,.006,.31+.16*cos(math.asin(r/.96))-.004,black(),p=o.base);q.location=(0,y,0)
o=start('vinyl','8a4fff')
box(.35,0,-.10,4.0,3.1,.2,mat('f4efe4',.35,0,.5),bev=.12,p=o.base);o.floor.location.z=-.2;disc(1.03,0,.05,steel(),p=o.base);disc(1.0,.05,.035,mat('0c0c0e',.24,0,.9))
for i in range(26):ring(.40+i*.0222,.0045,.0845,mat('1c1c20',.3,0,.5))
disc(.33,.08,.012,mat('18e06a',.5));ring(.24,.008,.092,mat('0c0c0e',.5));box(.0,.15,.094,.24,.035,.004,mat('0c0c0e',.5),bev=.001);box(.0,-.15,.094,.15,.02,.004,mat('0c0c0e',.5),bev=.001);disc(.03,.09,.05,steel(),.01)
arm=bpy.data.objects.new('ar',None);reg(arm,p=o.base);arm.location=(1.38,1.05,0);disc(.17,0,.16,steel(),p=arm);box(0,-.80,.2,.035,1.7,.035,steel(),bev=.015,p=arm);box(0,-1.68,.17,.12,.24,.06,black(),bev=.02,p=arm);box(0,.2,.2,.16,.2,.14,black(),bev=.03,p=arm)
o=start('orange','ff4f7b')
disc(1.0,0,.22,mat('ff8a00',.35,0,.4),.05);disc(.955,.215,.012,mat('fff0cf',.6),.004)
for i in range(10):
    a=tau*i/10;V=[];K=14;pts=[(.10,0)]+[(.87,(-.27+.54*j/K)) for j in range(K+1)]
    q=blob(lambda t:1/max(abs(cos(t))/.375,abs(sin(t))/(.222+.10*cos(t)),1e-3)*(.90+.05*cos(4*t)),.222,.035,mat('ff7a0a',.12,0,1,0,.35),n=64);q.location=(.51*cos(a),.51*sin(a),0);q.rotation_euler=(0,0,a)
o=start('button','19b5a5')
lathe([(0,.10),(.62,.10),(.72,.14),(.80,.24),(.90,.26),(.98,.2),(1.0,.1),(.96,0)],mat('ff4d3d',.2,0,1))
for i in range(4):q=disc(.12,.10,.012,mat('151517',.6),.004);q.location=(.25*cos(tau*i/4+pi/4),.25*sin(tau*i/4+pi/4),0);q=ring(.13,.022,.115,mat('ff6a58',.2,0,1));q.location=(.25*cos(tau*i/4+pi/4),.25*sin(tau*i/4+pi/4),0)
for a in(pi/4,-pi/4):box(0,0,.15,.56,.05,.04,mat('fff2d8',.7),rz=a,bev=.015)
o=start('gear','ffb02e')
g=mat('6f7f95',.25,1);lathe([(.62,.05),(.62,.24),(.66,.26),(.84,.26),(.86,.24),(.86,0)],g);disc(.24,0,.28,g,.03);disc(.10,.27,.02,mat('151517',.5),.003)
for i in range(16):pol(.92,tau*i/16,.13,.17,.17,.24,g,bev=.025)
for i in range(6):pol(.42,tau*i/6,.12,.44,.10,.14,g,bev=.03)
o=start('donut','5ec8ff')
ring(.66,.34,.30,mat('dc9a52',.5,0,0,0,.2));q=lathe([(.66+.35*cos(a),.31+.35*sin(a)) for a in [radians for radians in [rad(-8+196*i/28) for i in range(29)]]],mat('ff6fae',.15,0,1,0,.2));
for v in q.data.vertices:
    a=math.atan2(v.co.y,v.co.x);r=math.hypot(v.co.x,v.co.y);
    if v.co.z<.42:v.co.z+=.07*sin(a*9)+.05*sin(a*5+1)
for i in range(110):
    a=R.uniform(0,tau);b=R.uniform(rad(38),rad(142));r=.66+.355*cos(b);q=box(r*cos(a),r*sin(a),.31+.355*sin(b),.085,.024,.024,mat(R.choice(['fff36b','ffffff','4be0ff','8a4fff','5dff9b']),.3,0,.5),rz=R.uniform(0,pi),bev=.011);q.rotation_euler[1]=0
o=start('lens','d8dbe2')
lathe([(1.0,0),(1.0,.42),(.96,.46),(.88,.46),(.86,.42),(.72,.22),(.70,.22)],mat('1a1b1f',.3,0,.4))
for i in range(60):pol(.995,tau*i/60,.22,.03,.045,.26,mat('101114',.6),bev=.008)
for r,z,c in((.80,.36,'3a3b42'),(.70,.26,'2b2c33')):ring(r,.012,z,mat(c,.2,1))
lathe([(.70*sin(a),.12+.14*cos(a)) for a in [pi/2*i/16 for i in range(17)]],mat('1b0f4a',.03,0,1));lathe([(.34*sin(a),.225+.045*cos(a)) for a in [pi/2*i/12 for i in range(13)]],mat('0a6b8f',.03,0,1));disc(.16,.262,.012,mat('050508',.05,0,1),.004)
for i in range(12):text('50 mm f/1.4'[i%11],.92*cos(pi/2-i*.075),.92*sin(pi/2-i*.075),.465,.075,mat('ffffff',.5)).rotation_euler=(0,0,-i*.075)
pol(.92,-.9,.463,.05,.05,.006,mat('ff3b2f',.4),bev=.002)
o=start('pizza','2fbf71')
disc(1.06,0,.04,mat('b9824e',.5),p=o.base);slices=[]
def pz(x,y):return x,y
for i in range(8):
    a0=tau*i/8+.012;a1=tau*(i+1)/8-.012;am=(a0+a1)/2;e=bpy.data.objects.new('sl',None);reg(e);slices.append(e)
    lathe([(.0,.10),(.90,.10),(.90,.04),(0,.04)],mat('e6b566',.6),14,e,a0,a1);lathe([(.0,.125),(.80,.125),(.86,.115),(.88,.10),(0,.10)],mat('ffc845',.25,0,.5,0,.2),14,e,a0,a1,True);lathe([(.93+.075*cos(t),.105+.075*sin(t)) for t in [tau*j/16 for j in range(17)]],mat('d08a3c',.55),14,e,a0,a1)
    for r,da in((.34,.0),(.66,-.17),(.70,.2)):
        q=disc(.105,.122,.02,mat('c62f1d',.35,0,.4),.01,p=e,n=40);q.location=(r*cos(am+da),r*sin(am+da),0)
    for k in range(3):q=ball(R.uniform(.3,.78)*cos(am+(k-1)*.2),0,.135,.05,mat('3f8f2f',.5),(1.2,.55,.25),e,R.uniform(0,3));r=.3+.2*k+.05;t=am+(k-1)*.17;q.location=(r*cos(t),r*sin(t),.135)
o=start('melon','ff9ec4')
disc(1.0,0,.24,mat('1f8f4a',.3,0,.6),.05);disc(.955,.235,.012,mat('d9f5c0',.5),.004);disc(.90,.245,.012,mat('ff3f4e',.25,0,.6,0,.3),.004)
for r,k in((.38,7),(.60,11),(.78,15)):
    for i in range(k):q=ball(r*cos(tau*i/k+r),r*sin(tau*i/k+r),.258,.036,mat('1c1210',.2,0,1),(1.6,.85,.4),rz=tau*i/k+r)
o=start('fan','f7f2e9')
ring(.97,.03,.34,steel(),p=o.base);disc(.9,0,.06,mat('dfe8ea',.5),p=o.base)
for i in range(4):
    a=tau*i/4;V=[];F=[];K=12
    for j in range(K+1):
        u=j/K;r=.14+.74*u;w=.16+.34*sin(pi*min(1,u*.75+.12))
        for s in range(7):t=s/6-.5;V.append((r*cos(a+t*2*w+u*.35),r*sin(a+t*2*w+u*.35),.2+.13*t))
    F=[(j*7+s,(j+1)*7+s,(j+1)*7+s+1,j*7+s+1) for j in range(K) for s in range(6)];q=mesh(V,F,mat('2f7bff',.2,0,1));q.modifiers.new('s','SOLIDIFY').thickness=.012
disc(.17,.1,.24,mat('ffffff',.25,0,1),.05)
for r in(.3,.5,.7,.86):ring(r,.0075,.36,steel(),p=o.base)
for i in range(24):pol(.58,tau*i/24,.36,.80,.010,.010,steel(),bev=.003,p=o.base)
o=start('coin','2b2d42')
gd=mat('f2b632',.2,1);disc(.93,0,.10,gd,.01);lathe([(.86,.10),(.88,.14),(.98,.14),(1.0,.11),(1.0,0)],gd)
for i in range(72):pol(.83,tau*i/72,.10,.025,.02,.02,gd,bev=.005)
V=[(0,0,.145)]+[((.52 if i%2==0 else .21)*cos(pi/2+tau*i/10),(.52 if i%2==0 else .21)*sin(pi/2+tau*i/10),.10) for i in range(10)];mesh(V,[(0,1+i,1+(i+1)%10) for i in range(10)],gd,None,False)
o=start('umbrella','25506b')
uc=[mat('ffd23f',.4,0,.3),mat('ff5a3c',.4,0,.3)];ub=bpy.data.objects.new('ub',None);reg(ub)
for i in range(8):
    a0=tau*i/8;V=[];K=12;J=10
    for j in range(K+1):
        u=j/K
        for s in range(J+1):
            t=s/J;a=a0+t*tau/8;sag=1-.085*sin(pi*t)*u;V.append((u*sag*cos(a),u*sag*sin(a),1.0-.42*u*u+.03*(-sin(pi*t))*u))
    mesh(V,[(j*(J+1)+s,(j+1)*(J+1)+s,(j+1)*(J+1)+s+1,j*(J+1)+s+1) for j in range(K) for s in range(J)],uc[i%2],ub)
    for j in range(8,9):u0=j/9+.06;ball(u0*1.0*cos(a0)+.055*cos(a0),u0*sin(a0)+.055*sin(a0),1.0-.42*(u0+.055)**2,.026,steel(),(1,1,1),ub,a0)
disc(.045,.98,.10,steel(),.015,p=ub);rip=[]
for i in range(34):
    q=ring(.15,.0035,.004,mat('5f93ad',.2,0,.6),p=o.base,n=40);a=R.uniform(0,tau);r=R.uniform(.9,3.1);q.location=(r*cos(a)*.62,r*sin(a)*1.05,0);rip.append((q,R.randrange(14)))
drops=[]
for i in range(46):q=ball(R.uniform(-1.7,1.7),R.uniform(-3,3),0,.012,mat('dff2fb',.1,0,1,.6),(1,1,9),p=o.base);drops.append((q,R.uniform(0,1)))
o=start('washer','eef1f5')
box(0,0,-.22,3.6,9,.4,mat('fbfcfe',.25,0,.8),bev=.1,p=o.base);o.floor.location.z=-.5;lathe([(.78,.0),(.80,.10),(.90,.15),(1.0,.10),(1.0,-.02)],mat('cfd5dd',.15,1),p=o.base);disc(.79,-.02,.02,mat('5d6b7a',.4,.5))
for i in range(3):pol(.70,tau*i/3,.04,.14,.10,.07,mat('8d99a6',.3,.6))
cl=[]
for i,c in enumerate(['ff4f7b','2f7bff','ffd23f','ffffff','19b5a5','ff7a2a','8a4fff']):
    a=tau*i/7+.2;q=blob(lambda t,i=i:.36+.035*sin(2*t+i)+.03*sin(3*t+2*i),.02,.16+.02*i,mat(c,.8),n=72);q.location=(.42*cos(a),.42*sin(a),.004*i);q.rotation_euler=(0,0,i);cl.append(q)
for i in range(26):a=R.uniform(0,tau);r=.75*R.random()**.5;ball(r*cos(a),r*sin(a),.22+R.uniform(0,.03),R.uniform(.015,.04),mat('ffffff',.08,0,1,0,.4))
gl=lathe([(.79*sin(a),.06+.20*cos(a)) for a in [pi/2*i/16 for i in range(17)]],mat('ffffff',.0,0,0,0,0,1),p=o.base);gl.visible_shadow=False;disc(.13,0,.10,mat('cfd5dd',.2,1),.03,p=o.base).location=(-1.0,2.35,0);box(.6,2.35,.0,1.2,.36,.06,mat('20242b',.2,0,1),bev=.03,p=o.base);text('0:12',.6,2.35,.034,.24,mat('7dffb0',.5,0,0,3),p=o.base)
o=start('drain','8fd3dc');o.floor.location.z=-.35;disc(1.5,-.12,.12,mat('ffffff',.12,0,1),p=o.base) if 0 else None
lathe([(.0,-.14),(.17,-.12),(.20,-.05),(.55,.0),(.95,.05),(1.0,.08),(1.0,.0)],mat('ffffff',.1,0,1));lathe([(.17,-.11),(.24,-.035),(.6,.018),(.985,.07)],swirl('2f9fc4','e8fbff',3,7.5,.05,.3,.6));ring(.2,.03,-.05,mat('d9dde3',.12,1));disc(.185,-.125,.015,mat('020203',.9),.002)
for i in range(3):
    pass
# ================= timeline
def sm(t,a,b):
    if b==a:return float(t>=a)
    u=min(1,max(0,(t-a)/(b-a)));return u*u*(3-2*u)
def exi(t,a,b,p=3):return min(1,max(0,(t-a)/(b-a)))**p           # accelerate into a cut
def exo(t,a,b,p=3):return 1-(1-min(1,max(0,(t-a)/(b-a))))**p      # brake out of a cut
RAP=['vinyl','orange','button','gear','donut','lens','melon','wheel','coin','fan','coffee','clock','pan','umbrella','pizza','pizza']
T3=[k+'3' for k in RAP]
SH=[('clock',0,4),('coffee',4,7),('pan',7,10),('wheel',10,13),('light',13,16),('vinyl',16,18)]+[(k,18+i*.5,18.5+i*.5) for i,k in enumerate(T3[:15])]+[('pizza2',25.5,30),('grid',30,34),('umbrella2',34,38),('washer',38,41),('drain',41,44),('clock2',44,48)]
W=2.6
def shot(f):
    b=f/B
    for i,(k,a,z) in enumerate(SH):
        if a*B-1e-6<=f<z*B-1e-6 or i==len(SH)-1:return i,k,a,z,b
CUT=[a for _,a,_ in SH[1:]]
def omega(f):     # deg/frame; S-curve speed ramps meeting at every cut
    b=(f+.5)/B;i,k,a,z,_=shot(min(N-1,int(f)));base=dict(clock=0,coffee=1.5,pan=.35,wheel=11,light=0,vinyl=3.5,pizza2=.55,grid=2.4,umbrella2=1.3,washer=5,drain=3,clock2=0).get(k,3.4)
    if 18<=b<25.5:u=min((b-a),(z-b))*B;return base+13*max(0,1-u/3.2)**1.5
    pk=dict(clock=26,coffee=24,pan=22,wheel=20,vinyl=10,pizza2=9,umbrella2=20,washer=20,drain=14,clock2=0,light=0,grid=5).get(k,12);w=dict(clock=.55).get(k,.42)
    inn=0 if k in('clock','pan','light','clock2','grid','vinyl') else max(0,1-(b-a)/w)**2.2
    out=0 if k in('coffee','light','clock2','grid','vinyl','drain') else max(0,1-(z-b)/w)**2.2
    return base+pk*max(inn,out)
TH=[0]
for f in range(N+2):TH.append(TH[-1]+rad(-omega(f)))
def cam(f):       # -> x,y,width,roll,tilt
    i,k,a,z,b=shot(f);u=b-a;x=y=r=0;w=W
    beat=(b%1);punch=.10*math.exp(-beat*7)
    if k=='clock':
        w=W*(1.10-.10*sm(b,0,4));w*=1-.0*b
        if 3<=b<3.8:x=.035*sin(f*2.6);y=.03*sin(f*3.7+1)
        w*=1-.12*exi(b,3.5,4)
    elif k=='coffee':w=W*(1.16-.16*exo(u,0,.7));w*=(1-exi(u,2.05,3,2.4))+.018
    elif k=='pan':w=W*(.02+1.02*exo(u,0,.75,3.2));w*=1-.05*math.exp(-abs(u-1)*8)*(u>=1);w*=1-.10*exi(u,2.5,3)
    elif k=='wheel':w=W*(1.14-.14*exo(u,0,.5));y=.02*sin(f*1.9);x=9*exi(u,2.55,3,2.6)
    elif k=='light':
        ys=(2.6,0,-2.6);y=ys[0]+(ys[1]-ys[0])*sm(u,.78,1.02)+(ys[2]-ys[1])*sm(u,1.78,2.02);x=-9*(1-exo(u,0,.42,3.2));w=W*(1-.965*exi(u,2.35,3,2.6))
    elif k=='vinyl':w=W*(.10+.98*exo(u,0,1.1,2.6));w=w if u>1.1 else w
    elif k=='pizza2':w=W*(1.03-.03*sm(u,0,4))-W*punch*.35;r=0
    elif k=='grid':
        st=[(0,1),(1,3.05),(2,5.15)];w=W*(1+1.9*exo(u,0,.55,3)+1.7*exo(u,1,1.55,3)+1.3*exo(u,2,2.6,3));r=rad(-14)*sm(u,2,3.4)
        q=exi(u,3.15,4,2.6);x=0*q;w=w*(1-q)+W*1.0*q;gx,gy=GP;x=gx*q;y=gy*q;r*=1-q
    elif k=='umbrella2':w=W*(1.0+.10*sm(u,.2,3.4));w*=1-.12*exi(u,3.6,4)
    elif k=='washer':w=W*(1.12-.12*exo(u,0,.5));y=.012*sin(f*2.9);x=.012*sin(f*2.3)
    elif k=='drain':w=W*(1.10-.10*exo(u,0,.6));w*=(1-exi(u,1.7,3,2.6))+.012
    elif k=='clock2':w=W*(.012+1.088*exo(u,0,1.5,3.0))
    else:w=W*(1.07-.07*exo(u,0,.3))
    return x,y,w,r
# set dressing belongs to the station, not to the object, so it never spills over neighbouring grid tiles
def env(o,L):
    for q in L:
        for c in list(q.users_collection):c.objects.unlink(q)
        OB[o].env.objects.link(q)
        env(o,q.children)
env('wheel',[stripes]);env('umbrella',[q for q,_ in rip]+[q for q,_ in drops]);env('vinyl',[arm]+[q for q in OB['vinyl'].base.children if q.type=='MESH' and q.dimensions.x>3])
# grid station: one move that reveals every object of the film spinning in sync
start('grid','14151a',False);G=OB['grid'];names=['pizza','coffee','wheel','vinyl','orange','button','gear','donut','lens','melon','fan','coin','umbrella','pan','clock'];tiles=[]
order=[(0,0)]+[(c,r) for d in range(1,6) for r in range(-5,6) for c in range(-4,5) if max(abs(c),abs(r))==d]
G.inst=[];last=None
for j,(c,r) in enumerate(order):
    k='pizza' if j==0 else names[(j*7+3*r)%len(names)]
    if (c,r)==(1,1):k='umbrella'
    cell=2.9;cur=G;q=box(c*cell,r*cell,-.05,cell-.0,cell-.0,.1,mat(OB[k].bg,.75),bev=.001,p=G.base);e=bpy.data.objects.new('gi',None);e.instance_type='COLLECTION';e.instance_collection=OB[k].col;G.env.objects.link(e);e.location=(G.x+c*cell-OB[k].x,r*cell,.0+(.2 if k=='vinyl' else 0));
    if k in('vinyl',):e.location.z=.21
GP=(2.9,2.9)
for l,s in zip(G.lights,(6,6,6)):l.energy*=14;l.size*=2.6
for q in G.env.objects:
    if q.type=='LIGHT':q.location=(G.x+(q.location.x-G.x)*2.7,q.location.y*2.7,q.location.z*2.7)
# ================= keyframes
def key(o,path,f,v,idx=-1):
    if idx<0:setattr(o,path,v)
    else:getattr(o,path)[idx]=v
    o.keyframe_insert(path,index=idx,frame=f)
cams={}
for i,(k,a,z) in enumerate(SH):
    n=k.rstrip('23');o=OB[n];c=bpy.data.cameras.new('c');c.lens=80;c.sensor_fit='HORIZONTAL';c.sensor_width=36;c.clip_start=.003;q=bpy.data.objects.new('c',c);S.collection.objects.link(q);cams[i]=q
    top=dict(coffee=.60,vinyl=.09,pan=.06,clock=.38,drain=-.15,light=.46,umbrella=.8).get(n,.2)
    f0,f1=round(a*B),round(z*B)
    for f in range(f0-1 if 0 else f0,f1+1):
        x,y,w,r=cam(min(f,f1-1) if f==f1 else f)
        if f==f1:   # extrapolate for shutter
            p=cam(f1-2) if f1-2>=f0 else cam(f1-1);x,y,w,r=[2*u-v for u,v in zip((x,y,w,r),p)];w=max(.004,w)
        key(q,'location',f,(o.x+x,y,top+w*80/36));key(q,'rotation_euler',f,(0,0,r))
off={}
for i,(k,a,z) in enumerate(SH):
    n=k.rstrip('23');o=OB[n];f0,f1=round(a*B),round(z*B);ref=0
    if n in('clock',):ref=0 if k=='clock' and a==0 else (TH[f0+8] if k=='clock2' else 0)
    if k=='pan':ref=TH[f0+20]
    if k=='pizza2':ref=TH[f0]
    if n=='clock' and k=='clock2':ref=TH[f1]
    for f in range(f0,f1+1):key(o.rot,'rotation_euler',f,TH[f]-ref,2)
g0,g1=30*B,34*B
for n in names:
    for f in range(g0,g1+1):key(OB[n].rot,'rotation_euler',f,TH[f]-TH[g0]*(n=='pizza'),2)
# clock: 6:59:5x -> 7:00, second hand snaps every beat with overshoot
def snap(b,k0):n=math.floor(b);u=b-n;return n+k0+(1+.25*math.exp(-u*9)*cos(u*40) if u>0 else 0)
for (fa,fb,s0) in((0,60,-4),(660,720,-8)):
    for f in range(fa,fb+1):
        b=(f-fa)/B;u=b%1;n=math.floor(b);p=n-1+min(1,u*B/2)+(.22*math.exp(-u*7)*sin(u*30) if u*B>2 else 0);sec=s0+1+p
        key(sh,'rotation_euler',f,-tau*sec/60,2);mi=59+min(1,max(0,(sec+60)/60)) if 0 else (60 if sec>=-.05 else 59.0+(60+sec)/60*.98);key(mh,'rotation_euler',f,-tau*mi/60,2);key(hh,'rotation_euler',f,-tau*(6+mi/60)/12,2)
        ringing=fa==0 and 3<=b<4;key(ham,'rotation_euler',f,.20*sin(f*2.9)*ringing,2);key(bells,'location',f,(.012*sin(f*3.3)*ringing,.012*sin(f*2.1)*ringing,0))
# egg drops in on beat 8, squash & settle
for f in range(7*B,10*B+1):
    b=f/B;u=b-8;z=3.2*(1-exi(b,7.35,8,2)) if u<0 else 0;s=1 if u<0 else 1+.22*math.exp(-u*6)*cos(u*24);key(egg,'location',f,(0,.0,z));key(egg,'scale',f,(s,s,1/s) if u>=0 else ((.62,.62,1.5) if b>7.45 else (0,0,0)))
key(egg,'scale',10*B+2,(1,1,1));key(egg,'location',10*B+2,(0,0,0))
for f in range(10*B,13*B+1):key(stripes,'location',f,(4-(f-150)*.62%2.6-6,0,0) if 0 else (6-(f-150)*.55,0,0))
for j,L in enumerate(lamps):
    for f in range(13*B,16*B+1):b=f/B-13;on=(b>=j and b<j+1) or (j==2 and b>=2);L.default_value=(3.2*(1+.8*math.exp(-(b-j)*8)) if on else .02);L.keyframe_insert('default_value',frame=f)
for f in range(16*B,18*B+1):b=f/B-16;key(arm,'rotation_euler',f,rad(8)-rad(38)*sm(b,.45,1.35),2);key(arm,'location',f,(1.38,1.05,.14*(1-sm(b,1.6,1.95))))
key(arm,'location',19*B,(1.38,1.05,0))
# pizza: a slice disappears every half beat, like a clock hand
sl=slices
for j in range(8):
    e=sl[(9-j)%8];fr=round((26+j*.5)*B)
    key(e,'scale',0,(1,1,1));key(e,'scale',fr-1,(1,1,1));am=tau*((9-j)%8+.5)/8;key(e,'location',fr-2,(0,0,0))
    key(e,'location',fr+3,(2.6*cos(am),2.6*sin(am),1.2));key(e,'scale',fr+3,(1,1,1));key(e,'scale',fr+4,(0,0,0));key(e,'scale',450-1,(0,0,0)) if 0 else None
# regrow for the grid
for j,e in enumerate(sl):
    key(e,'scale',30*B+14,(0,0,0));key(e,'location',30*B+14,(0,0,0));key(e,'scale',30*B+20,(1,1,1))
for f in range(34*B,38*B+1):
    b=f/B-34;s=1 
    for q,ph in rip:
        k_=((f+ph)%14)/14;q.scale=(.2+1.5*k_,)*2+(max(.02,1-k_),);q.keyframe_insert('scale',frame=f)
    for q,ph in drops:u=((f/9+ph)%1);key(q,'location',f,3.6-3.6*u,2)
for f in range(34*B-1,38*B+1):b=f/B-34;s=1-.10*math.exp(-max(0,b)*5)*cos(b*18)*(b>=0);key(ub,'scale',f,(s,s,1/s))
for f in range(38*B,41*B+1):
    for i,q in enumerate(cl):a=tau*i/7+.2;r=.42+.10*sin(f*.21+i*2);key(q,'location',f,(r*cos(a),r*sin(a),.03+.03*sin(f*.17+i)))
def act(o):
    for l in getattr(o.animation_data.action,'layers',[]):
        for s in l.strips:
            for cb in s.channelbags:yield from cb.fcurves
for a in bpy.data.actions:
    for l in a.layers:
        for s in l.strips:
            for cb in s.channelbags:
                for fc in cb.fcurves:
                    for kp in fc.keyframe_points:kp.interpolation='LINEAR'
# slices need holds
for e in sl:
    for fc in act(e):
        if fc.data_path=='scale':
            for kp in fc.keyframe_points:kp.interpolation='CONSTANT' if kp.co.x<450 else 'LINEAR'
# ================= render
out,pct,spp,f0,f1,step=A[0],int(A[1]),int(A[2]),int(A[3]),int(A[4]),int(A[5]);os.makedirs(out,exist_ok=True)
r=S.render;r.engine='CYCLES';r.resolution_x=1080;r.resolution_y=1920;r.resolution_percentage=pct;r.use_motion_blur=True;r.motion_blur_shutter=.55;r.motion_blur_position='START';C=S.cycles;C.samples=spp;C.use_adaptive_sampling=True;C.adaptive_threshold=.02;C.use_denoising=True;C.max_bounces=6;C.diffuse_bounces=2;C.glossy_bounces=3;C.transmission_bounces=4;C.caustics_reflective=C.caustics_refractive=False
S.view_settings.view_transform='Standard';S.view_settings.exposure=-.42
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.62,.70,.85,1);w.node_tree.nodes['Background'].inputs[1].default_value=.38
if 'GPU' in A:
    p=bpy.context.preferences.addons['cycles'].preferences;p.compute_device_type='OPTIX';p.get_devices()
    for d in p.devices:d.use=d.type=='OPTIX'
    C.device='GPU';C.denoiser='OPTIX'
r.image_settings.file_format='PNG';r.use_persistent_data=False;t0=time.time();done=0;LIM=float(os.environ.get('LIM','1e9'))
fr=range(f0,f1,step) if '+' not in ''.join(A[6:7]) else [int(v) for v in A[6].split('+')]
base=[(l,l.energy) for l in OB['clock'].lights]
for f in fr:
    p=f'{out}/{f:04d}.png'
    if os.path.exists(p) and os.path.getsize(p)>1000:continue
    if time.time()-t0>LIM:print('LIMIT');break
    i,k,a,z,b=shot(f);n=k.rstrip('23');S.frame_set(f)
    for m,o in OB.items():
        o.env.hide_render=m!=n;o.col.hide_render=m!=n and not n=='grid'
    if n=='grid':
        for m,o in OB.items():o.col.hide_render=False
    S.camera=cams[i];night=k=='clock2';d=1 if not night else (.17 if b<47 else 1)
    for l,e in base:l.energy=e*d
    w.node_tree.nodes['Background'].inputs[1].default_value=.38*(d if d==1 else .42)
    r.filepath=p;bpy.ops.render.render(write_still=True);done+=1
print('DONE',done,round(time.time()-t0,1),'s')
