# LIGHT / INDIA (beats 24-28): the last picture burns away from the middle, a glowing edge eating outwards. Twelve clay lamps on a dark floor are lit one per drum stroke around the Hindi word for lamp.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
from score import TABLA
G0,G1=338,394;S=reset();setup(S);world((.6,.5,1.),.010);random.seed(5)
setm(plane(90),M('floor',(.035,.008,.022),.6,bump=(300,.2)));GD=M('gold',(.90,.62,.22),.3,metal=1);CL=M('clay',(.34,.11,.045),.8);MG=M('genda',(.75,.28,.012),.7);WH=M('chalk',(.80,.78,.72),.9)
W1=cglyph('\u0926\u0940\u092a','RozhaOne-Regular.ttf',2.1,.14,.012);W1.location=(0,-.05,.02);setm(W1,GD);RD=3.9;DY=[]
for i in range(12):
    a=pi/2-2*pi*i/12;e=empty((RD*cos(a),RD*sin(a),0));o=lathe([(.0,.02),(.34,.04),(.5,.16),(.56,.3),(.5,.3),(.42,.2),(.0,.16)],40);setm(o,CL);o.parent=e
    fm=M('flame',(1,1,1),.4,emit=((1.,.55,.12),0.));f=lathe([(.0,0),(.11,.1),(.13,.22),(.07,.42),(.0,.62)],20,(.28,0,.2));setm(f,fm);f.parent=e;f.visible_shadow=False;DY.append((e,f,fm,point((.28,0,.5),0,(1.,.55,.2),.08,e)))
DOTS=[]
for k,(r,n,m) in enumerate(((2.75,28,WH),(5.0,40,MG),(5.6,46,WH))):
    o=join([disc(.09,(r*cos(2*pi*i/n),r*sin(2*pi*i/n),.003),14,.03) for i in range(n)]);only(o);bpy.ops.object.transform_apply(location=True);setm(o,m);DOTS.append(o)
B=redball(.28);ST=[t for t,nm in TABLA]
cam=camera(60);HC=13*60/36;E0=Vector((0,0,HC));RG,W=rig(E0,QDOWN,60,HC-5.);Hh=W*.75;pm,ptx=pipmat(emit=.8,rough=.6);SHT=piece(((0,0),(1,0),(1,1),(0,1)),W,Hh,(0,0),0);SHT.parent=RG;setm(SHT,pm)
T_=pm.node_tree;N=T_.nodes;out=[n for n in N if n.type=='OUTPUT_MATERIAL'][0];cur=out.inputs['Surface'].links[0].from_socket
tc=N.new('ShaderNodeTexCoord');v1=N.new('ShaderNodeVectorMath');v1.operation='SUBTRACT';v1.inputs[1].default_value=(.5,.5,0);v2=N.new('ShaderNodeVectorMath');v2.operation='MULTIPLY';v2.inputs[1].default_value=(1,.75,1);v3=N.new('ShaderNodeVectorMath');v3.operation='LENGTH'
nz=N.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=7.;nz.inputs['Detail'].default_value=4.;ma=N.new('ShaderNodeMath');ma.operation='MULTIPLY_ADD';ma.inputs[1].default_value=.16;RV=N.new('ShaderNodeValue');RV.outputs[0].default_value=-1.
sb=N.new('ShaderNodeMath');sb.operation='SUBTRACT';keep=N.new('ShaderNodeMath');keep.operation='GREATER_THAN';keep.inputs[1].default_value=0.;rim=N.new('ShaderNodeMath');rim.operation='LESS_THAN';rim.inputs[1].default_value=.03;em=N.new('ShaderNodeEmission');em.inputs[0].default_value=(1.,.38,.06,1);em.inputs[1].default_value=5.
tr=N.new('ShaderNodeBsdfTransparent');m1=N.new('ShaderNodeMixShader');m2=N.new('ShaderNodeMixShader');L=T_.links.new
L(tc.outputs['UV'],v1.inputs[0]);L(v1.outputs[0],v2.inputs[0]);L(v2.outputs[0],v3.inputs[0]);L(tc.outputs['UV'],nz.inputs['Vector']);L(nz.outputs[0],ma.inputs[0]);L(v3.outputs['Value'],ma.inputs[2]);L(ma.outputs[0],sb.inputs[0]);L(RV.outputs[0],sb.inputs[1]);L(sb.outputs[0],keep.inputs[0]);L(sb.outputs[0],rim.inputs[0])
L(rim.outputs[0],m1.inputs[0]);L(cur,m1.inputs[1]);L(em.outputs[0],m1.inputs[2]);L(keep.outputs[0],m2.inputs[0]);L(tr.outputs[0],m2.inputs[1]);L(m1.outputs[0],m2.inputs[2]);L(m2.outputs[0],out.inputs['Surface'])
def pre(g):
    b=g/SPB;RV.outputs[0].default_value=-.02+.95*cl((b-24.0)/.95)**1.25;pipset(ptx,'china',g)
rgf=random.Random(9)
for g in range(G0-6,G1+24):
    b=g/SPB
    for i,(e,f,fm,l) in enumerate(DY):
        t=ST[i];on=sm((b-t)/.12) if b>=t else 0.;fl=1+.18*rgf.uniform(-1,1);f.scale=(on*(1+.1*rgf.uniform(-1,1)),on,max(on*fl,.001));key(f,g,'scale');ekey(fm,g,7*on);lkey(l,g,16*on*fl)
    u=(b-25)/.16;s=(1.6-.6*eo(u)) if u>0 else .001;W1.scale=(s,s,1);key(W1,g,'scale')
    for k,o in enumerate(DOTS):u=(b-(24.5+k))/.3;s=back(u,1.6) if u>0 else .001;o.scale=(s,s,1);o.rotation_euler=(0,0,.05*b*(1 if k%2 else -1));key(o,g,'scale','rotation_euler')
    T=[23.5]+ST+[28.6];i=max(k for k,t in enumerate(T) if b>=t) if b>=T[0] else 0;t0,t1=T[i],T[min(i+1,len(T)-1)];u=(b-t0)/max(t1-t0,1e-6);rp=lambda j:Vector((2.75*cos(pi/2-2*pi*(j-1)/12),2.75*sin(pi/2-2*pi*(j-1)/12),0));p=rp(max(i,1)).lerp(rp(i+1),sm(u))
    B.location=(p.x,p.y,.3+(4. if i==0 else .8+1.6*(t1-t0))*hop(u));key(B,g,'location')
    w=cl((b-24)/4);v=sm((b-24.1)/1.5);camblend(cam,E0,QDOWN,orbit((0,-.2,.2),19.5-1.5*w,-10+20*w,62-12*w),(0,-.2,.2),v);key(cam,g)
area((0,-6,12),(0,0,0),200,12,(.7,.75,1.));area((0,2,7),(0,0,0),420,3.5,(1.,.8,.55))
print('BUILT s05',round(time.time()-T0,1),flush=True);render(S,G0,G1,pre,tag='india',mpost=20)
