# SHADOW (beats 8-16): the last picture is a blind - its slats turn edge-on and it is pulled up. Behind it the word is nowhere in the room; only its shadow is, thrown on the wall by a lamp that jumps on every kick.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
from score import KB
G0,G1=113,225;S=reset();setup(S);world((.6,.7,1.),.010);random.seed(2)
setm(plane(140),M('floor',(.03,.03,.035),.45,coat=.2));wall=plane(140,(0,4,0));wall.rotation_euler=(pi/2,0,0);setm(wall,M('wall',(.17,.16,.15),.92,bump=(220,.2)))
WT=Vector((.2,4,3.4));LP0=Vector((-6.2,-10,2.3));INK=M('ink',(.01,.01,.01),.9);E=empty(LP0+.15*(WT-LP0));E.rotation_mode='QUATERNION';E.rotation_quaternion=qlook(LP0,WT);LT=[]
for o in glyphs('SHADOW',ff('Bodoni'),.15,.01,.0,1.08,(0,0,0),anchor=(.5,.5,0)):p=Vector(o.location);o.parent=E;o.location=p;setm(o,INK);LT.append(o)
sp=spot(LP0,WT,0,27,(1.,.82,.56),.012,.6);GE=empty(LP0+.07*(WT-LP0));GE.rotation_mode='QUATERNION';GE.rotation_quaternion=qlook(LP0,WT);GB=[]
for k in range(11):
    me=bpy.data.meshes.new('gb');me.from_pydata([(-.7,-.031,0),(.7,-.031,0),(.7,.031,0),(-.7,.031,0)],[],[(0,1,2,3)]);o=bpy.data.objects.new('gb',me);S.collection.objects.link(o);o.parent=GE;o.location=(0,(k-5)*.06,0);setm(o,INK);GB.append(o);FE=empty(LP0+.11*(WT-LP0));FE.rotation_mode='QUATERNION';FE.rotation_quaternion=qlook(LP0,WT);FH=empty((.30,.30,0));FH.parent=FE;FN=[]
for k in range(3):
    me=bpy.data.meshes.new('fb');me.from_pydata([(.02,-.012,0),(.36,-.018,0),(.36,.018,0),(.02,.012,0)],[],[(0,1,2,3)]);o=bpy.data.objects.new('fb',me);S.collection.objects.link(o);o.parent=FH;o.rotation_euler=(0,0,2*pi*k/3);setm(o,INK)
neon=area((9,-2,5),(0,4,3.2),0,2.5,(1.,.04,.16));cool=area((-9,-8,6),(0,4,3),0,8,(.25,.55,1.));TY=M('typed',(.55,.53,.48),.8);sl=text('EPISODE  3',ff('SpecialElite'),.2,.004,0,1.1);place(sl,(0,0,0),(-3.3,3.985,1.15));sl.rotation_euler=(pi/2,0,0);setm(sl,TY)
B=redball(.3);HK=[t for t in KB if 8<=t<16.2];T6=HK[:6]
cam=camera(50);E0=Vector((1.2,-10.5,3.3));Q0=qlook(E0,(.2,4,3.3));RG,W=rig(E0,Q0,50,5.);Hh=W*.75;pm,ptx=pipmat(emit=.8,rough=.6,back=(.02,.02,.02));NS=9;SL=[]
for k in range(NS):o=piece(((0,k/NS),(1,k/NS),(1,(k+1)/NS),(0,(k+1)/NS)),W,Hh,(0,0),0);o.parent=RG;setm(o,pm);SL.append((o,Vector(o.location)))
MT=[motes(0,((-7,5),(-9,3.8),(.5,6.5)),1),motes(0,((-7,5),(-9,3.8),(.5,6.5)),2)]
for g in range(G0-6,G1+24):
    b=g/SPB;drift(MT,g,b-8)
    for k,(o,p) in enumerate(SL):o.rotation_euler=(radians(88)*sm((b-8.0-.035*(NS-1-k))/.42),0,0);o.location=p+Vector((0,Hh*1.25*cl((b-8.55)/.45)**2,0));key(o,g,'rotation_euler','location')
    for k,o in enumerate(GB):o.rotation_euler=(radians(73)*sm((b-8.0-.05*k)/.55),0,0);o.location.y=(k-5)*.06;key(o,g,'rotation_euler','location')
    FH.rotation_euler=(0,0,-2*pi*(b-8)/6.);key(FH,g,'rotation_euler');lkey(neon,g,(120 if b>=9 else 0)*(.82+.18*sin(b*23.)*sin(b*7.1)));lkey(cool,g,60)
    for i,o in enumerate(LT):u=(b-T6[i])/.18;s=back(u,2.) if u>0 else .001;o.scale=(s,s,s);key(o,g,'scale')
    J=[t for t in HK if t>=12];n=sum(sm((b-t)/.3) for t in J);lp=LP0+Vector((0,0,.03*n));look(sp,lp,WT);key(sp,g);pk=sum(math.exp(-(b-t)*6) for t in HK if b>=t);lkey(sp,g,(30000+12000*pk))
    T=[7.4]+HK+[16.6];i=max(k for k,t in enumerate(T) if b>=t) if b>=T[0] else 0;t0,t1=T[i],T[min(i+1,len(T)-1)];u=(b-t0)/max(t1-t0,1e-6);xa=-4.2+8.4*((i*5)%11)/10;xb=-4.2+8.4*(((i+1)*5)%11)/10
    B.location=(xa+(xb-xa)*u,2.6,.3+(1.+1.9*(t1-t0))*hop(u));key(B,g,'location')
    w=wflow(b,8,16);v=sm((b-8.05)/1.0);camblend(cam,E0,Q0,orb(E0+Vector((-.4*w,1.0*w,-.4*w)),(.2+.3*w,4,3.3-.15*w),radians(13)*w),(.2+.3*w,4,3.3-.15*w),v);key(cam,g)
print('BUILT s02',round(time.time()-T0,1),flush=True);render(S,G0,G1,lambda g:pipset(ptx,'light',g),tag='shadow',mpost=20)
