# CONTROL DESK - one take; a finger-guide dot operates everything. python desk.py out pct spp f0 f1 step [a+b+c] [GPU]
import bpy,math,sys,os,random,time,json
from math import sin,cos,pi,tau,radians as rad
from mathutils import Vector
A=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
HERE=os.path.dirname(os.path.abspath(__file__));FPS=30;B=15;NB=50;N=NB*B
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;R=random.Random(4)
def lin(h):
    c=[int(h[i:i+2],16)/255 for i in(0,2,4)];return tuple(((x+.055)/1.055)**2.4 if x>.04 else x/12.92 for x in c)+(1,)
_m={}
def mat(h,rough=.5,metal=0,coat=0,emit=0,new=False,grain=0):
    k=(h,rough,metal,coat,emit,grain)
    if k in _m and not new:return _m[k]
    m=bpy.data.materials.new(h);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];I=b.inputs;I['Base Color'].default_value=lin(h);I['Roughness'].default_value=rough;I['Metallic'].default_value=metal;I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=.12
    I['Emission Color'].default_value=lin(h);I['Emission Strength'].default_value=emit
    if grain:
        g=t.nodes.new('ShaderNodeTexCoord');n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=90;n.inputs['Detail'].default_value=3;u=t.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=grain;u.inputs['Distance'].default_value=.004;t.links.new(g.outputs['Object'],n.inputs[0]);t.links.new(n.outputs[0],u.inputs['Height']);t.links.new(u.outputs[0],I['Normal'])
    if not new:_m[k]=m
    return m
def emis(m):return m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
def reg(o,m=None,p=None,smooth=True):
    for c in list(o.users_collection):c.objects.unlink(o)
    S.collection.objects.link(o);o.parent=p
    if m and hasattr(o.data,'materials'):o.data.materials.clear();o.data.materials.append(m)
    if smooth and o.type=='MESH':
        for q in o.data.polygons:q.use_smooth=True
    return o
def empty(x,y,z,p=None):e=bpy.data.objects.new('e',None);reg(e,p=p);e.location=(x,y,z);return e
def mesh(V,F,m,p=None,smooth=True):d=bpy.data.meshes.new('m');d.from_pydata(V,[],F);d.update();return reg(bpy.data.objects.new('m',d),m,p,smooth)
def lathe(P,m,n=96,p=None,at=(0,0,0)):
    q=len(P);V=[(r*cos(tau*i/n),r*sin(tau*i/n),z) for i in range(n) for r,z in P];F=[(i*q+j,((i+1)%n)*q+j,((i+1)%n)*q+j+1,i*q+j+1) for i in range(n) for j in range(q-1)]
    o=mesh(V,F,m,p);e=o.modifiers.new('e','EDGE_SPLIT');e.split_angle=rad(35);o.location=at;return o
def disc(r,z,h,m,bev=.02,p=None,at=(0,0,0),n=96):return lathe([(0,z+h),(r-bev,z+h),(r-bev*.3,z+h-bev*.3),(r,z+h-bev),(r,z),(0,z)],m,n,p,at)
def ringg(r,t,z,m,p=None,at=(0,0,0)):return lathe([(r+t*cos(a),z+t*sin(a)) for a in [tau*i/16 for i in range(17)]],m,96,p,at)
def box(x,y,z,sx,sy,sz,m,bev=.03,p=None,rz=0,seg=3):
    bpy.ops.mesh.primitive_cube_add(size=1);o=bpy.context.object;o.scale=(sx,sy,sz);bpy.ops.object.transform_apply(location=False,rotation=False);o.location=(x,y,z);o.rotation_euler=(0,0,rz);b=o.modifiers.new('b','BEVEL');b.width=min(bev,sx*.49,sy*.49,sz*.49);b.segments=seg;o=reg(o,m,p,True);e=o.modifiers.new('e','EDGE_SPLIT');e.split_angle=rad(40);return o
FT=bpy.data.fonts.load(os.path.join(HERE,'anton.ttf'))
def text(s,x,y,z,sz,m,p=None,al='CENTER'):
    c=bpy.data.curves.new('t','FONT');c.body=s;c.font=FT;c.size=sz;c.align_x=al;c.align_y='CENTER';c.extrude=.004;o=bpy.data.objects.new('t',c);reg(o,m,p,False);o.location=(x,y,z);return o
def key(o,path,f,v,idx=-1):
    if idx<0:setattr(o,path,v)
    else:getattr(o,path)[idx]=v
    o.keyframe_insert(path,index=idx,frame=f)
def ekey(inp,f,v):inp.default_value=v;inp.keyframe_insert('default_value',frame=f)
def cl(x):return min(1,max(0,x))
def sm(b,a,z):u=cl((b-a)/(z-a));return u*u*(3-2*u)
def exo(b,a,z,p=3):return 1-(1-cl((b-a)/(z-a)))**p
def spring(b,t,k=9,w=30):return 0 if b<t else 1-math.exp(-(b-t)*k)*cos((b-t)*w)
INK='1d1f24';CR='e9e2d3';OR='ff5a1f';YE='ffb81c';TE='1f8a83';RD='e0221b';WH='fbf8f0'
ink=mat(INK,.6);cream=mat(CR,.62,grain=.25);dark=mat('24262c',.55,grain=.25);alu=mat('b9bcc2',.34,1);blk=mat('101114',.6)
# ---------- slabs: a stack of separate modules, small dark gaps between them
MOD=[]
def module(y0,y1,m,x=0,w=6.4):o=box(x,(y0+y1)/2,-.25,w,abs(y0-y1)-.06,.5,m,bev=.07);MOD.append(o);
def screws(y0,y1,w=6.4):
    for x in(-w/2+.28,w/2-.28):
        for y in(y0-.28,y1+.28):disc(.085,0,.03,alu,.01,at=(x,y,0));box(x,y,.032,.11,.018,.01,blk,.001,rz=R.uniform(0,3))
BASE=box(0,-14,-.9,300,300,.4,mat('15161a',.8),bev=.01)
Y=dict(pw=0,tg=-3.3,fd=-7.2,kn=-12.0,bt=-16.9,pads=-22.0,jk=-27.2,keys=-31.2,jk2=-35.2,red=-40.4)
module(2.6,-1.75,cream);module(-1.75,-4.75,dark);module(-4.75,-9.65,cream);module(-9.65,-14.5,mat(YE,.6,grain=.25));module(-14.5,-19.3,dark);module(-19.3,-24.8,cream);module(-24.8,-29.3,mat(TE,.6,grain=.25));module(-29.3,-33.2,dark);module(-33.2,-37.3,mat(TE,.6,grain=.25));module(-37.3,-43.6,cream)
for a,b in((2.6,-1.75),(-1.75,-4.75),(-4.75,-9.65),(-9.65,-14.5),(-14.5,-19.3),(-19.3,-24.8),(-24.8,-29.3),(-29.3,-33.2),(-33.2,-37.3),(-37.3,-43.6)):screws(a,b)
lamps=[]    # (emission input, on-beat, strength)
def led(x,y,c,on,s=6,r=.07,p=None):
    m=mat(c,.4,0,0,.0,new=True);ringg(r+.03,.022,.01,alu,p,(x,y,0));o=lathe([(r*sin(a),.02+r*.8*cos(a)) for a in [pi/2*i/8 for i in range(9)]],m,32,p,(x,y,0));lamps.append((emis(m),on,s));return emis(m)
P=[]        # finger path keys (beat,x,y,ease)
# ---------- 1 power rocker  (beat 3 -> down)
y=Y['pw'];text('POWER',0,y+1.55,0,.42,ink);box(0,y,.05,1.35,2.3,.12,blk,.08);rk=empty(0,y,.12);box(0,0,.10,1.06,2.0,.34,mat(OR,.42),.10,rk);text('I',0,-.55,.275,.42,mat(WH,.6),rk);text('O',0,.55,.275,.42,mat(WH,.6),rk)
led(-1.6,y,'35ff7a',4,8,.10);led(1.6,y,'35ff7a',4,8,.10)
for f in range(0,N+1):b=f/B;key(rk,'rotation_euler',f,rad(9)*(1-2*min(1.08,(sm(b,3.75,4) if b<4 else 1+.10*math.exp(-(b-4)*9)*sin((b-4)*34)))),0)
P+=[(0,0,y+.62),(3.2,0,y+.62),(4,0,y-.62)]
# ---------- 2 toggles, one flick per half beat (5,5.5,6,6.5,7)
y=Y['tg'];TG=[]
for i in range(5):
    x=-2.2+1.1*i;t=5+.5*i;disc(.30,0,.05,alu,.02,at=(x,y,0),n=6);disc(.20,.05,.05,alu,.015,at=(x,y,0));e=empty(x,y,.06);lathe([(0,.92),(.09,.91),(.125,.84),(.115,.74),(.075,.45),(.06,0)],alu,32,e);led(x,y+.80,[YE,OR,'ff3b6b','39b6ff','35ff7a'][i],t,9,.085);text(str(i+1),x,y-.78,0,.24,mat('8d9098',.6));TG.append(t)
    for f in range(0,N+1):b=f/B;key(e,'rotation_euler',f,rad(30)*(-1+2*(sm(b,t-.12,t+.02)+.12*math.exp(-max(0,b-t)*12)*sin(max(0,b-t)*45)*(b>=t))),1)
P+=[(4.6,-2.75,y+.15)]+[(5+.5*i,-2.2+1.1*i+.12,y+.15) for i in range(5)]+[(7.3,2.65,y)]
# ---------- 3 fader (8 -> 11 up)
y=Y['fd'];text('VOLUME',1.35,y+1.55,0,.40,ink);box(-1.0,y,.0,.20,3.7,.03,blk,.01)
for i in range(11):box(-1.75,y-1.6+.32*i,.0,.42 if i%5==0 else .24,.035,.012,ink,.002)
fd=empty(-1.0,y-1.6,0);box(0,0,.22,1.05,.62,.40,blk,.09,fd);box(0,0,.425,.95,.055,.012,mat(OR,.5),.003,fd)
def fy(b):return y-1.6+3.2*(.45*exo(b,8,8.8)+.30*exo(b,9,9.8)+.25*exo(b,10,10.8))
for f in range(0,N+1):key(fd,'location',f,fy(f/B),1)
for i in range(12):
    m=mat(['35ff7a','35ff7a',YE,OR][i//3],.5,0,0,0,new=True);box(1.35,y-1.6+.25*i,.03,1.25,.17,.05,m,.02);lamps.append((emis(m),('vu',i),5))
P+=[(7.85,-1.0,y-1.6)]+[(8+.1*k,-1.0,None) for k in range(0,30)]
P=[(q[0],q[1],fy(q[0])) if q[2] is None else q for q in P]
# ---------- 4 knob (12 -> 15.5): one and a half turns
y=Y['kn'];text('FILTER',0,y+2.05,0,.36,ink);kn=empty(0,y,0);disc(1.36,0,.06,blk,.02,at=(0,y,0))
V=[(0,.80),(.86,.80),(.94,.77),(.97,.70),(1.02,.16),(1.12,.10),(1.12,.05)];lathe(V,mat(WH,.45),96,kn)
for i in range(36):box(1.0*cos(tau*i/36),1.0*sin(tau*i/36),.42,.07,.065,.50,mat(WH,.45),.02,kn,rz=tau*i/36)
box(0,.62,.805,.12,.46,.02,mat(OR,.5),.004,kn)
def ka(b):return rad(135)-rad(540)*(.42*sm(b,12,13)+.30*sm(b,13,14)+.28*sm(b,14,15))
for f in range(0,N+1):key(kn,'rotation_euler',f,ka(f/B),2)
for i in range(24):
    a=rad(225)-rad(270)*i/23;m=mat(OR,.5,0,0,0,new=True);box(1.68*cos(a),y+1.68*sin(a),.02,.20,.07,.05,m,.015,rz=a);lamps.append((emis(m),12.1+2.9*i/23,7))
P+=[(11.8,1.30*cos(ka(12)+pi/2),y+1.30*sin(ka(12)+pi/2))]+[(12+.05*k,1.30*cos(ka(12+.05*k)+pi/2),y+1.30*sin(ka(12+.05*k)+pi/2)) for k in range(0,61)]
# ---------- 5 big arcade button: held breath, press on 16
y=Y['bt'];ringg(1.36,.16,.05,alu,at=(0,y,0));bt=empty(0,y,0);bm=mat(RD if 0 else OR,.38,0,.25,0,new=True);lathe([(0,.62),(.75,.60),(1.02,.55),(1.15,.45),(1.19,.30),(1.19,0)],bm,96,bt);text('DROP',0,0,.635,.62,mat(WH,.6),bt);lamps.append((emis(bm),('beat',16,20),2.4))
def pr(b,t,d=.14):return -d*sm(b,t-.10,t)*(1 if b<t+.18 else math.exp(-(b-t-.18)*14)*cos((b-t-.18)*30))
for f in range(0,N+1):b=f/B;key(bt,'location',f,pr(b,16,.30),2)
P+=[(15.55,0,y),(17.1,0,y)]
# ---------- 6 pads: syncopated run 18-26
y=Y['pads'];PC=['ff5a1f','ffb81c','39b6ff','ff3b6b','fbf8f0','35d07a','ffb81c','8a5bff','ff5a1f'];PADT=[(18,0),(18.75,1),(19.5,2),(20,5),(20.75,4),(21.5,3),(22,6),(22.75,7),(23.5,8),(24,5),(24.5,4),(25,1),(25.5,4)]
def pc(i):return(-1.72+1.72*(i%3),y+1.72-1.72*(i//3))
for i in range(9):
    x,yy=pc(i);box(x,yy,.0,1.56,1.56,.10,blk,.12);m=mat(PC[i],.55,0,0,0,new=True);e=empty(x,yy,0);box(0,0,.20,1.36,1.36,.30,m,.13,e,seg=5);ts=[t for t,j in PADT if j==i];lamps.append((emis(m),('hits',ts),3.0))
    for f in range(0,N+1):b=f/B;key(e,'location',f,sum(pr(b,t,.13) for t in ts),2)
P+=[(17.6,*pc(0))]
for (t,i),nx in zip(PADT,PADT[1:]+[(27,None)]):P+=[(t,*pc(i)),(t+.18,*pc(i))]
# ---------- 7 cable: grab the plug, pull it out on 28 (silence); 9 plug in on 36
def cable(pts,r,m):
    c=bpy.data.curves.new('c','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=6;c.resolution_u=24;s=c.splines.new('BEZIER');s.bezier_points.add(len(pts)-1)
    for q,pt in zip(s.bezier_points,pts):q.co=pt;q.handle_left_type=q.handle_right_type='AUTO'
    return reg(bpy.data.objects.new('c',c),m),s
def socket(x,y):disc(.46,0,.07,alu,.02,at=(x,y,0),n=6);ringg(.27,.06,.07,alu,at=(x,y,0));disc(.21,.055,.02,blk,.004,at=(x,y,0))
def plugobj(m):
    e=empty(0,0,0);lathe([(0,0),(.07,.02),(.085,.10),(.06,.15),(.09,.19),(.09,.55),(.0,.55)],alu,32,e);lathe([(.0,.5),(.20,.5),(.24,.54),(.24,1.05),(.17,1.22),(.13,1.5),(0,1.5)],m,48,e)
    for i in range(3):ringg(.245,.014,.64+.13*i,blk,e)
    return e
y=Y['jk'];text('MAIN OUT',0,y+1.45,0,.40,mat(WH,.6));socket(-1.5,y);text('LIVE',-1.5,y-1.0,0,.26,mat(WH,.6));led(1.5,y,'ff3b2f',('range',0,28),9,.12)
y2=Y['jk2'];text('PLUG IT BACK IN',0,y2+1.35,0,.36,mat(WH,.6));socket(1.5,y2);led(-1.5,y2,'35ff7a',36,12,.12)
cm=mat(YE,.5)
def plug(x0,y0,tpull,mode):
    e=plugobj(cm);cb,s=cable([(0,0,0)]*3,.085,cm)
    for f in range(0,N+1):
        b=f/B
        if mode=='out':
            u=sm(b,27.45,28) if b<28 else 1;v=exo(b,28,28.9,2.5);x=x0+2.0*v;yy=y0-.15*v;z=-.48+.70*u*(b>27.4)+.30*v;tilt=rad(62)*v+rad(5)*sin(b*30)*(27<b<27.95)*.6;end=(4.6,y0+1.6,.12)
        else:
            u=sm(b,34.6,35.5);v=1-(1-cl((b-35.75)/.25))**1 if b<36 else 1;v=cl((b-35.72)/.28)**2.2;x=x0-2.7*(1-u);yy=y0-.35*(1-u);z=.30-.78*v+.25*(1-u);tilt=-rad(55)*(1-u);end=(-4.6,y0-1.7,.12)
        key(e,'location',f,(x,yy,z));key(e,'rotation_euler',f,(0,tilt,0));top=Vector((x+1.45*sin(tilt),yy,z+1.45*cos(tilt)));dr=Vector((sin(tilt),0,cos(tilt)))
        P3=[top,top+dr*.45+Vector((end[0]-top.x,end[1]-top.y,0))*.28-Vector((0,0,.15)),Vector(end)]
        for q,c in zip(s.bezier_points,P3):q.co=c;q.keyframe_insert('co',frame=f)
        L=P3[1]-P3[0]
        for q,h in zip(s.bezier_points,(dr*.35,L*.35,Vector((end[0],0,0)).normalized()*.5)):
            q.handle_left_type=q.handle_right_type='FREE';q.handle_left=q.co-h;q.handle_right=q.co+h;q.keyframe_insert('handle_left',frame=f);q.keyframe_insert('handle_right',frame=f)
plug(-1.5,Y['jk'],28,'out');plug(1.5,y2,36,'in')
P+=[(26.6,-1.5,Y['jk']+.05),(27.45,-1.5,Y['jk']+.05),(28,-1.42,Y['jk']),(28.7,1.45,Y['jk']-.1)]
# ---------- 8 keys: no music, only clicks 30-34
y=Y['keys'];KT=[(30,0),(30.5,1),(30.75,2),(31.25,3),(31.75,4),(32,5),(32.5,4),(32.75,3),(33,2),(33.25,1),(33.5,2),(33.75,3),(34,4)]
KC=[CR,CR,OR,CR,CR,TE]
for i in range(6):
    x=-2.45+.98*i;e=empty(x,y,0);m=mat(KC[i],.55,0,0,0,new=True);box(x,y,.0,.92,1.02,.08,blk,.05);o=lathe([(0,0)],blk) if 0 else None;box(0,0,.30,.84,.94,.42,m,.14,e,seg=5);text('SOUND'[i] if i<5 else '!',0,0,.515,.40,ink if i not in(2,5) else mat(WH,.6),e);ts=[t for t,j in KT if j==i];lamps.append((emis(m),('hits',ts),1.1))
    for f in range(0,N+1):b=f/B;key(e,'location',f,sum(pr(b,t,.17) for t in ts),2)
P+=[(29.5,-2.45,y)]
for t,i in KT:P+=[(t,-2.45+.98*i,y),(t+.09,-2.45+.98*i,y)]
P+=[(34.6,-1.2,y2-.35),(35.5,1.5,y2),(36,1.5,y2),(36.4,1.5,y2)]
# ---------- 10 the red button
y=Y['red'];hz=mat(YE,.6)
for i in range(16):
    for s in(1,-1):
        yy=y+s*2.05;x=-2.62+.35*i;mesh([(x,yy-.16,.006),(x+.18,yy-.16,.006),(x+.34,yy+.16,.006),(x+.16,yy+.16,.006)],[(0,1,2,3)],ink,None,False)
text('DO NOT',0,y+2.75 if 0 else y+1.52,0,.0001,ink);text('DO NOT PRESS',0,y-1.55,0,.52,ink)
disc(1.18,0,.10,blk,.03,at=(0,y+.2,0));ringg(1.02,.09,.10,alu,at=(0,y+.2,0));rb=empty(0,y+.2,0);rm=mat(RD,.35,0,.3,0,new=True);lathe([(0,.58),(.55,.56),(.80,.50),(.88,.40),(.90,.1)],rm,96,rb);lamps.append((emis(rm),('red',),1))
for f in range(0,N+1):b=f/B;key(rb,'location',f,-.34*sm(b,47.93,48)+.0*b,2)
Q=y+.2;P+=[(43.7,1.7,Q+1.0),(44.5,0,Q),(45,1.25,Q-.55),(45.6,-1.25,Q-.45),(46.3,-.75,Q+.8),(47,0,Q+.1),(48,0,Q),(50,0,Q)]
# reveal (37-43): camera pulls right back over the whole running desk; the dot rides down the middle
P+=[(37.2,0,Y['jk2']+.6),(38,-2.0,-31.2),(39,2.0,-22),(40,-2.0,-14),(41,2.0,-22),(42,-1.6,-31.2),(43,1.7,-37.4)]
P.sort(key=lambda q:q[0])
def dot(b):
    for q,w in zip(P,P[1:]):
        if q[0]<=b<=w[0]:
            d=w[0]-q[0]
            if d<1e-6:continue
            u=(b-q[0])/d;u=u if d<=.11 else u*u*(3-2*u);u=1-(1-u)**1.0 if d<=.11 else u;return q[1]+(w[1]-q[1])*u,q[2]+(w[2]-q[2])*u
    return P[-1][1],P[-1][2]
# ---------- lamp animation
for inp,on,s in lamps:
    for f in range(0,N+1):
        b=f/B;bt_=math.exp(-(b%1)*4);v=0
        rev=36<=b<44
        if isinstance(on,(int,float)):v=s*(1+1.2*math.exp(-(b-on)*5)) if b>=on else 0;v*=.55+.45*bt_ if b>on+1 else 1
        elif on[0]=='vu':
            i=on[1];lev=0 if b<8 else 12*(fy(b)-Y['fd']+1.6)/3.2*(.72+.28*bt_);lev=lev if not 28<=b<36 else 0;v=s if i<lev else 0
        elif on[0]=='beat':v=0 if b<16 else s*(math.exp(-(b-16)*2) if b<17 else .6*bt_*(not 28<=b<36))
        elif on[0]=='hits':
            v=sum(s*math.exp(-(b-t)*3.2) for t in on[1] if b>=t)
            if rev and on[1] and b>=36:v+=s*.7*math.exp(-((b+on[1][0]*.25)%1)*4)
        elif on[0]=='range':v=s if 0.0<=b<on[2] and b>=4 else 0
        elif on[0]=='red':v=0 if b<43 else .25+(.9*math.exp(-((b)%1)*5) if b<48 else 0)
        if b<4 and on!=4:v=0
        if 28<=b<36 and on[0] if isinstance(on,tuple) else 0:v=v if on[0] in('hits','red') else 0
        if isinstance(on,(int,float)) and 28<=b<36 and on<28:v*=.12
        if b>=48:v=0
        ekey(inp,f,min(v,14))
for a in bpy.data.actions:
    for l in a.layers:
        for s in l.strips:
            for cbg in s.channelbags:
                for fc in cbg.fcurves:
                    for kp in fc.keyframe_points:kp.interpolation='LINEAR'
# ---------- the wall: the same desk again and again, revealed when the sound comes back
DK=bpy.data.collections.new('desk')
for o in list(S.collection.objects):
    if o is not BASE:S.collection.objects.unlink(o);DK.objects.link(o)
S.collection.children.link(DK);WALL=[]
for i in range(-5,6):
    for j in(-1,0,1):
        if i==0 and j==0:continue
        e=bpy.data.objects.new('i',None);e.instance_type='COLLECTION';e.instance_collection=DK;S.collection.objects.link(e);e.location=(6.46*i,46.2*j+(7.7*(i%3) if i else 0),0);WALL.append(e)
# ---------- camera: slight tilt, follows the dot lazily
VW=6.9;c=bpy.data.cameras.new('c');c.lens=70;c.sensor_fit='HORIZONTAL';c.sensor_width=36;cam=bpy.data.objects.new('c',c);S.collection.objects.link(cam);S.camera=cam;TL=rad(16)
CK=[(0,.2,6.3),(4,-.2,6.5),(5,-3.0,6.9),(7.2,-3.4,6.9),(8,-7.0,7.0),(11,-7.2,7.0),(12,-11.8,7.0),(15,-12,6.6),(15.8,-16.8,5.9),(16,-16.9,5.8),(16.35,-16.9,7.6),(17.2,-17.4,7.2),(18,-21.7,7.2),(26,-22.1,7.2),(26.8,-27,7.0),(28,-27.2,6.9),(29,-27.9,7.0),(30,-31,7.0),(34,-31.3,7.0),(35,-35,6.9),(35.9,-35.2,6.4),(36,-35.2,6.4),(37.4,-29,13),(39.5,-21,24),(41.2,-22,24),(43.6,-39.8,8.2),(44.5,-40.4,7.2),(47.9,-40.3,5.6),(50,-40.3,5.6)]
def cm_(b):
    for q,w in zip(CK,CK[1:]):
        if q[0]<=b<=w[0]:u=(b-q[0])/(w[0]-q[0]);u=u*u*(3-2*u);return q[1]+(w[1]-q[1])*u,math.exp(math.log(q[2])*(1-u)+math.log(w[2])*u)
    return CK[-1][1:]
def camsm(b):
    n=9;v=[cm_(max(0,b+(i-n//2)*.035)) for i in range(n)];y,w=[sum(q[i] for q in v)/n for i in(0,1)]
    if b>=16:w*=1-.03*math.exp(-(b-16)*6)*cos((b-16)*26)
    return y,w
def setcam(b):
    y,w=camsm(b);d=w*70/36;x=.10*dot(b)[0];cam.location=(x,y-d*sin(TL),d*cos(TL)+.2);cam.rotation_euler=(TL,0,-x*.02)
for f in range(-1,N+2):
    setcam(max(0,f/B));cam.keyframe_insert('location',frame=f);cam.keyframe_insert('rotation_euler',frame=f)
# ---------- light: near dark until the power comes on
L=[]
for loc,sz,en,col in(((-5,6,9),5,1500,'fff0dc'),((6,-3,8),7,420,'cfe0ff')):
    l=bpy.data.lights.new('l','AREA');l.size=sz;l.color=lin(col)[:3];o=bpy.data.objects.new('l',l);S.collection.objects.link(o);L.append((l,o,loc,en))
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'];bg.inputs[0].default_value=(.70,.78,.92,1)
def lights(b):
    y,wd=camsm(b);k=max(1,wd/7.0);on=(.24 if b<4 else 1-.55*math.exp(-(b-4)*7)*(sin((b-4)*40)>0)) if b<48 else 0
    if 28<=b<36:on*=1-.50*sm(b,28,28.25)
    if 35.9<=b:on=on if b<36 else (1-.5*math.exp(-(b-36)*8) if b<48 else 0)
    if 44<=b<48:on*=1-.35*sm(b,44,47.5)
    for l,o,loc,en in L:l.energy=en*on*k*k;l.size=(5 if en>1000 else 7)*k;o.location=(loc[0]*k,y+loc[1]*k,loc[2]*k);o.rotation_euler=(Vector((0,y,0))-o.location).to_track_quat('-Z','Y').to_euler()
    bg.inputs[1].default_value=.42*on
# ================= render
if __name__=='__main__':
    from bpy_extras.object_utils import world_to_camera_view as wv
    out,pct,spp,f0,f1,step=A[0],int(A[1]),int(A[2]),int(A[3]),int(A[4]),int(A[5]);os.makedirs(out,exist_ok=True)
    r=S.render;r.engine='CYCLES';r.resolution_x=1080;r.resolution_y=1920;r.resolution_percentage=pct;r.use_motion_blur=True;r.motion_blur_shutter=.45;r.motion_blur_position='START';C=S.cycles;C.samples=spp;C.use_adaptive_sampling=True;C.adaptive_threshold=.02;C.use_denoising=True;C.max_bounces=5;C.diffuse_bounces=2;C.glossy_bounces=2;C.caustics_reflective=C.caustics_refractive=False
    S.view_settings.view_transform='Standard';S.view_settings.exposure=-.35
    if 'GPU' in A:
        p=bpy.context.preferences.addons['cycles'].preferences;p.compute_device_type='OPTIX';p.get_devices()
        for d in p.devices:d.use=d.type=='OPTIX'
        C.device='GPU';C.denoiser='OPTIX'
    r.image_settings.file_format='PNG';r.use_persistent_data=False;t0=time.time();done=0;LIM=float(os.environ.get('LIM','1e9'))
    D=[]
    for f in range(0,N):
        S.frame_set(f);x,y=dot(f/B);v=wv(S,cam,Vector((x,y,.45)));D.append((round(v.x,5),round(1-v.y,5),round(camsm(f/B)[1],3)))
    json.dump(D,open(os.path.join(out,'dot.json'),'w'))
    fr=range(f0,f1,step) if '+' not in ''.join(A[6:7]) else [int(v) for v in A[6].split('+')]
    for f in fr:
        q=f'{out}/{f:04d}.png'
        if os.path.exists(q) and os.path.getsize(q)>1000:continue
        if time.time()-t0>LIM:print('LIMIT');break
        S.frame_set(f);lights(f/B)
        for e in WALL:e.hide_render=f<36*B+3;r.filepath=q;bpy.ops.render.render(write_still=True);done+=1
    print('DONE',done,round(time.time()-t0,1),'s')
