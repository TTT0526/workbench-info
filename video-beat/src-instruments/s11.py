# END (beats 60-64): back on the drum. The last hit goes through the skin: the picture tears into eight flaps that fold down into the dark, one question at the bottom, lights out.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
G0,G1=844,900;S=reset();setup(S);world((0,0,0),0.);ZF=-3.1
setm(plane(40,(0,0,ZF)),woodm((.035,.015,.008),(.10,.045,.02),(1,6,6),.6));w=cyl(5.6,3.6,(0,0,ZF+1.8),96);setm(w,M('in',(.05,.01,.008),.8))
CRM=M('cream',(.84,.80,.70),.8);F=ff('Archivo');tx=text('AGAIN?',F,1.0,.05,.004,1.02);place(tx,(.5,.5,0),(-.35,-.05,ZF+.01));setm(tx,CRM);B=redball(.46)
pm,ptx=pipmat(emit=.8,rough=.6,back=(.62,.58,.5));P=[(-4.,-3.),(0,-3.),(4.,-3.),(4.,0),(4.,3.),(0,3.),(-4.,3.),(-4.,0)];C=Vector((.25,-.1));FL=[]
for k in range(8):
    A_,B_=Vector(P[k]),Vector(P[(k+1)%8]);e=(B_-A_).normalized();n=Vector((-e.y,e.x));h=empty((A_.x,A_.y,0));h.rotation_euler=(0,0,math.atan2(e.y,e.x));V=[];U=[]
    for q in(A_,B_,C):v=q-A_;V.append((v.dot(e),v.dot(n),0));U.append((q.x/8+.5,q.y/6+.5))
    me=bpy.data.meshes.new('flap');me.from_pydata(V,[],[(0,1,2)]);l=me.uv_layers.new(name='UVMap')
    for i in range(3):l.data[i].uv=U[i]
    o=bpy.data.objects.new('flap',me);S.collection.objects.link(o);setm(o,pm);o.parent=h;FL.append(h)
cam=camera(60);E0=Vector((0,0,8*60/36));lt=area((0,0,6),(0,0,ZF),0,5,(1.,.93,.82),spread=radians(70))
def pre(g):
    b=g/SPB;pipemit(pm,.8*(1-sm((b-62.5)/.7)));pipset(ptx,'tutti',g)
for g in range(G0-6,G1+4):
    b=g/SPB
    for k,h in enumerate(FL):th=radians(98)*back((b-60.0-.015*k)/.55,1.5) if b>60 else 0.;h.rotation_euler=(-th,0,h.rotation_euler[2]);key(h,g,'rotation_euler')
    u=(b-59.5)/.5
    if b<60:z=7*(1-cl(u))**1.0+.46
    else:
        t=b-60;z=max(ZF+.46,.46+ZF*cl(t/.22)) if t<.22 else ZF+.46+.9*hop((t-.22)/.5)+.3*hop((t-.72)/.3)
    x=C.x+(2.75-C.x)*sm((b-60)/1.0);y=C.y+(-.05-C.y)*sm((b-60)/1.0);B.location=(x,y,z);key(B,g,'location')
    lkey(lt,g,2600*sm((b-60.0)/.4)*(1-sm((b-62.5)/.7)))
    look(cam,E0+Vector((0,0,-1.1*sm((b-60)/3.5))),(0,1e-4,0));cam.rotation_quaternion=QDOWN.copy();key(cam,g)
print('BUILT s11',round(time.time()-T0,1),flush=True);render(S,G0,G1,pre,tag='end',mpre=4,mpost=0)
