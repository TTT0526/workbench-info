# LIGHT / FRANCE (beats 28-32): the last picture melts and runs down like wax. Behind it, daylight comes through a rose window from high behind: every hand-drum stroke opens more panes, and their colours land on the floor around the back-lit word.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
from score import DJ
DAY=float(os.environ.get('DAY','210000'));G0,G1=394,450;S=reset();setup(S);world((.5,.6,1.),.006);random.seed(6)
setm(plane(140),M('floor',(.16,.155,.15),.5,bump=(90,.12)));WE=empty((0,4.9,4.45));WE.rotation_euler=(pi/2,0,0);WE.scale=(.85,.85,.85);STN=M('stone',(.045,.043,.04),.9,bump=(60,.4))
ns=64;V=[(3.56*cos(2*pi*k/ns),3.56*sin(2*pi*k/ns),0) for k in range(ns)]+[(120*cos(2*pi*k/ns),120*sin(2*pi*k/ns),0) for k in range(ns)];me=bpy.data.meshes.new('wall');me.from_pydata(V,[],[(k,(k+1)%ns,ns+(k+1)%ns,ns+k) for k in range(ns)]);wl=bpy.data.objects.new('wall',me);S.collection.objects.link(wl);wl.parent=WE;setm(wl,STN)
COL=[(1.,.03,.02),(.02,.10,1.),(1.,.42,.02),(.02,.7,.15),(.45,.04,1.)];SPEC=[(0,0,.46,1.,0.,COL[2],0)]
for i in range(6):a=2*pi*i/6;SPEC.append((1.12*cos(a),1.12*sin(a),.34,1.6,a,COL[i%2],1+i//2))
for i in range(12):a=2*pi*(i+.5)/12;SPEC.append((2.55*cos(a),2.55*sin(a),.46,1.75,a,COL[(i%3)+2 if i%2 else i%2],4+i//2))
for i in range(12):a=2*pi*i/12;SPEC.append((1.85*cos(a),1.85*sin(a),.13,1.,0.,COL[3],10))
NG=220;xs=(np.arange(NG)+.5)/NG*7.2-3.6;X,Y=np.meshgrid(xs,xs);keep=np.hypot(X,Y)<3.6
for x,y,r,sx,a,c,grp in SPEC:u=(X-x)*cos(a)+(Y-y)*sin(a);v=-(X-x)*sin(a)+(Y-y)*cos(a);keep&=~((u/(r*sx))**2+(v/r)**2<.94)
h=7.2/NG;VV=[(-3.6+i*h,-3.6+j*h,0) for j in range(NG+1) for i in range(NG+1)];FF=[(j*(NG+1)+i,j*(NG+1)+i+1,(j+1)*(NG+1)+i+1,(j+1)*(NG+1)+i) for j in range(NG) for i in range(NG) if keep[j,i]];me=bpy.data.meshes.new('trac');me.from_pydata(VV,[],FF);tc=bpy.data.objects.new('trac',me);S.collection.objects.link(tc);tc.parent=WE;setm(tc,M('tracery',(.015,.015,.016),.7));PN=[]
def glass(c,k):
    m=bpy.data.materials.new('gl%d'%k);m.use_nodes=True;T=m.node_tree;N=T.nodes;N.clear();o=N.new('ShaderNodeOutputMaterial');mx=N.new('ShaderNodeMixShader');df=N.new('ShaderNodeBsdfDiffuse');df.inputs[0].default_value=(.012,.012,.013,1);ad=N.new('ShaderNodeAddShader');tr=N.new('ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(*c,1);em=N.new('ShaderNodeEmission');em.inputs[0].default_value=(*c,1);em.inputs[1].default_value=.55
    T.links.new(tr.outputs[0],ad.inputs[0]);T.links.new(em.outputs[0],ad.inputs[1]);T.links.new(df.outputs[0],mx.inputs[1]);T.links.new(ad.outputs[0],mx.inputs[2]);T.links.new(mx.outputs[0],o.inputs[0]);mx.inputs[0].default_value=0.;return m,mx
for k,(x,y,r,sx,a,c,grp) in enumerate(SPEC):m,mx=glass(c,k);o=flat([circ(x,y,r*1.03,26,sx,a)],.0);setm(o,m);o.parent=WE;PN.append((mx,grp))
IV=M('ivory',(.82,.79,.71),.6);LT=[]
for o in glyphs('LUMI\u00c8RE',ff('Playfair'),1.1,.3,.012,1.12,(0,0,0),anchor=(.5,0,0)):
    p=Vector(o.location);o.rotation_euler=(pi/2,0,0);o.location=(p.x,-.6,p.y);setm(o,IV);LT.append(o)
B=redball(.3);HT=[t for t,k in DJ];day=spot((0,17,13.35),(0,-1,0),0,27,(1.,.93,.82),.10,.15);fill=area((0,-12,6),(0,0,1.5),0,10,(.6,.72,1.))
cam=camera(50);E0=Vector((0,-16,3.6));Q0=qlook(E0,(0,0,3.3));RG,W=rig(E0,Q0,50,5.);Hh=W*.75;pm,ptx=pipmat(emit=.8,rough=.6,back=(.03,.02,.02));SHT,BASE=grid(W,Hh,64,48);SHT.parent=RG;setm(SHT,pm)
xn=BASE[:,0]/W+.5;yn=BASE[:,1]/Hh+.5;SP=.75+.5*np.sin(xn*23.)*np.sin(xn*7.3+1.)+.35*np.sin(xn*61.+2.)
def pre(g):
    b=g/SPB;t=max(b-28.0,0);co=BASE.copy();d_=np.maximum(t*2.3*SP-.25*yn,0)**2;co[:,1]-=d_*Hh*(1.5-.6*yn);co[:,0]+=.05*np.sin(yn*9+xn*30)*np.minimum(d_,1.);setco(SHT,co);pipset(ptx,'india',g)
MT=[motes(170,((-5,5),(-7,4.5),(.2,8)),1),motes(170,((-5,5),(-7,4.5),(.2,8)),2)]
for g in range(G0-6,G1+24):
    b=g/SPB;drift(MT,g,b-28)
    for mx,grp in PN:t=HT[min(grp,len(HT)-1)];v=(sm((b-t)/.12) if b>=t else 0.)*(1-sm((b-32.0-.03*grp)/.25));mx.inputs[0].default_value=v;mx.inputs[0].keyframe_insert('default_value',frame=g)
    lkey(day,g,DAY);lkey(fill,g,170*(1-sm((b-32.0)/.4)))
    T=[27.5]+HT+[32.6];i=max(k for k,t in enumerate(T) if b>=t) if b>=T[0] else 0;t0,t1=T[i],T[min(i+1,len(T)-1)];u=(b-t0)/max(t1-t0,1e-6);X_=[-3.6+7.2*((j*5)%12)/11 for j in range(len(T)+1)];B.location=(X_[i]+(X_[i+1]-X_[i])*u,-2.6,.3+(4. if i==0 else .9+1.7*(t1-t0))*hop(u));key(B,g,'location')
    w=wflow(b,28,32,1.);v=sm((b-28.05)/1.0);camblend(cam,E0,Q0,orb(E0+Vector((1.6*w,1.0*w,1.2*w)),(0,0,3.0-.5*w),radians(12)*w),(0,0,3.0-.5*w),v);key(cam,g)
print('BUILT s06',round(time.time()-T0,1),flush=True);render(S,G0,G1,pre,tag='france',mpost=20)
