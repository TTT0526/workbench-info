# FOCUS (beats 44-52): an iris closes on the last picture and opens on five letters standing at five different distances. Only one is sharp at a time; every long violin note pulls the focus to the next.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
from score import VLN,VSP
G0,G1=619,731;S=reset();setup(S);world((.5,.6,1.),.006);random.seed(9)
setm(plane(400),M('floor',(.02,.02,.024),.22,coat=.5));IV=M('ivory',(.82,.79,.71),.5);CY=-3.;H=.16;DEP=[3.,4.4,6.3,8.7,12.];SX=[-.16,-.08,0,.08,.16];F=ff('DMSerif');LT=[]
for ch,d,sx in zip('FOCUS',DEP,SX):o=text(ch,F,.06*d,.018*d,.002*d);place(o,(.5,0,0),(0,0,0));o.rotation_euler=(pi/2,0,0);o.location=(sx*d,CY+d,0);setm(o,IV);LT.append(o)
BK=[]
for i in range(70):
    c=random.choice([(1.,.62,.3),(1.,.8,.55),(.5,.7,1.),(1.,.25,.15)]);m=M('bk%d'%i,(0,0,0),.5,emit=(c,0.));o=sphere(random.uniform(.035,.07),(random.uniform(-9,9),CY+random.uniform(17,28),random.uniform(.1,6)));setm(o,m);BK.append((m,random.random()))
sun((-.45,.6,-.65),2.6,3.,(1.,.92,.8));sun((.5,-.7,-.3),.9,3.,(.6,.75,1.));B=redball(1.)
cam=camera(85);cam.data.dof.use_dof=True;E0=Vector((-.12,CY,H));TG=lambda x:Vector((x*.3,CY+6,.24));Q0=qlook(E0,TG(-.12));RG,W=rig(E0,Q0,85,1.2);Hh=W*.75
pm,ptx=pipmat(emit=.8,rough=.6,back=(0,0,0));SHT=piece(((0,0),(1,0),(1,1),(0,1)),W,Hh,(0,0),0);SHT.parent=RG;setm(SHT,pm);BLM=M('blade',(.05,.05,.055),.32,metal=1);BL=[];R0=.78*W
for k in range(8):
    e=empty((0,0,0));e.parent=RG;e.location=(0,0,.004+.002*k);me=bpy.data.meshes.new('bl');me.from_pydata([(0,-3*W,0),(3*W,-3*W,0),(3*W,3*W,0),(0,3*W,0)],[],[(0,1,2,3)]);o=bpy.data.objects.new('bl',me);S.collection.objects.link(o);o.parent=e;setm(o,BLM);o.visible_shadow=False;BL.append((e,o))
bl=area(E0+Vector((.5,-.2,.6)),RG.location,0,1.)
NT=[(44.,0),(46.,1),(47.,2),(48.,3),(51.,4)];VT=[t for t,_,_,_ in VSP if t<52]
def fd(b):
    d=DEP[0]
    for t,i in NT:
        if b>=t-.12:d=d+(DEP[i]-d)*sm((b-t+.12)/.3)
    return d
for g in range(G0-6,G1+24):
    b=g/SPB;r=R0*(1-sm((b-44.0)/.3)) if b<44.34 else R0*sm((b-44.38)/.5)
    for k,(e,o) in enumerate(BL):e.rotation_euler=(0,0,2*pi*k/8+.9*(1-r/R0));o.location=(r,0,0);key(e,g,'rotation_euler');key(o,g,'location')
    SHT.scale=(1,1,1) if b<44.33 else (.001,.001,.001);key(SHT,g,'scale');lkey(bl,g,9 if b<44.95 else 0)
    d=fd(b);fs=64. if b<44.36 else 64*(1-sm((b-44.36)/.5))+.8;fs=fs+(11-.8)*sm((b-51.5)/.45) if b>=51.5 else fs;cam.data.dof.focus_distance=1.2 if b<44.36 else d;cam.data.dof.aperture_fstop=fs;cam.data.keyframe_insert('dof.focus_distance',frame=g);cam.data.keyframe_insert('dof.aperture_fstop',frame=g)
    pk=sum(math.exp(-(b-t)*7) for t in VT if b>=t)
    for m,ph in BK:ekey(m,g,14*(1+.9*pk*(1 if ph<.5 else .2))*(.75+.25*sin(b*1.3+ph*20)))
    j=max([i for t,i in NT if b>=t],default=0);tj=NT[j][0];u=cl((b-(tj-.4))/.4) if j>0 else 1.;ja=max(j-1,0);dd=DEP[ja]+(DEP[j]-DEP[ja])*u;sx=SX[ja]+(SX[j]-SX[ja])*u;s=.016*dd
    nx=[t for t,i in NT if t>b];
    if nx and b>=nx[0]-.4:jn=min(j+1,4);u=cl((b-(nx[0]-.4))/.4);dd=DEP[j]+(DEP[jn]-DEP[j])*u;sx=SX[j]+(SX[jn]-SX[j])*u;s=.016*dd
    else:u=0 if j>0 else 0
    hp=hop(u) if (nx and b>=nx[0]-.4) else 0.;drop=2.5*(1-eo((b-44.45)/.45)) if b<44.9 else 0.;B.scale=(s,s,s);B.location=(sx*dd,CY+dd,.06*dd+s+.05*dd*hp+drop);key(B,g,'scale','location')
    w=(cl((b-44.9)/7.1)+.35*surge(b,[44.9,46.,47.,48.,51.,52.])/5.+.15*cl((b-51.25)/.75)**2.5)/1.2;x=-.08+.11*w;look(cam,(x,CY,H),TG(x));key(cam,g)
print('BUILT s09',round(time.time()-T0,1),flush=True);render(S,G0,G1,lambda g:pipset(ptx,'reflect',g),tag='focus',mpost=20)
