# ANGLE (beats 20-24): five slabs scattered through a dark hall. Only one camera position lines them up into a word.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
G0,G1=386,441;S=reset();setup(S,view='AgX - High Contrast');world((.010,.011,.014),1.);setm(plane(300),M('floor',(.05,.05,.055),.45,bump=(20,.04)))
area((0,2,11),(0,3,0),5200,7,(1.,.93,.84));area((-9,14,5),(0,3,1),3000,1.6,(.7,.82,1.));area((0,-12,2),(0,0,1),160,6)
CF=Vector((0,-12,.12));o=text('ANGLE','Cinzel-800.ttf',1.45,.18,.008,trk=1.04);o.rotation_euler=(pi/2,0,0);only(o);bpy.ops.object.transform_apply(rotation=True);lo,hi=bbl(o);o.location=(-(lo[0]+hi[0])/2-.2,-(lo[1]+hi[1])/2,-lo[2]);bpy.ops.object.transform_apply(location=True)
L=split(o,(.5,.5,0));assert len(L)==5,len(L);W=M('white',(.82,.80,.77),.75,spec=.3);SC=[1.5,.66,1.22,.82,1.05]
for l,s in zip(L,SC):setm(l,W);p=Vector(l.location);l.location=CF+s*(p-CF);l.scale=(s,s,s)
R=.2;B=redball(R);pb=Vector(((hi[0]-lo[0])/2-.2+R+.22,0,R));sb=.74;B.location=CF+sb*(pb-CF);B.scale=(sb,sb,sb);BZ=B.location.z
tg=Vector((0,2.5,.9));v=CF-Vector((0,0,.85));dF=v.length;elF=math.degrees(math.asin(v.z/dF))
SPH=track([(0,(17,58,34),0,'sm'),(20.9,(19,-24,70),.45,'out'),(21.9,(15.5,-74,13),.45,'out'),(22.62,(dF,0,elF),.45,'out')])
TG=track([(0,tuple(tg),0,'sm'),(22.62,(0,0,.85),.45,'out')]);cam=camera(40)
d0,a0,l0=SPH(20.);e0=orbit(TG(20.),d0,a0+3*sin(26.),l0);look(cam,e0,TG(20.));q0=cam.rotation_quaternion.copy();DW=5.6;dr=(Vector(TG(20.))-e0).normalized();hg=empty(e0+dr*(DW*40/36)+q0@Vector((-DW/2,0,0)));hg.rotation_mode='QUATERNION'
door=quad(0,-DW*.375,DW,DW*.375);door.parent=hg;pm,ptx=pipmat(emit=.9,rough=.6,back=(.7,.7,.68));setm(door,pm)
for g in range(G0-6,G1+10):
    b=g/SPB-8;d,az,el=SPH(b);u=cl((b-20)/4);look(cam,orbit(TG(b),d,az+3*sin(b*1.3)*(1-sm((b-22.6)/.4)),el),TG(b));key(cam,g)
    hg.rotation_quaternion=q0@Quaternion((0,1,0),radians(118)*sm((b-20.03)/.62));key(hg,g,'rotation_quaternion')
    B.location.z=BZ+2.2*(1-cl((b-19.85)/.35))**2+.5*hop((b-23.1)/.4)+2.6*cl((b-23.75)/.25)**2;key(B,g,'location')
print('BUILT s6',round(time.time()-T0,1),flush=True);render(S,G0,G1,lambda g:pipset(ptx,'order',g),tag='angle',mpost=8)
