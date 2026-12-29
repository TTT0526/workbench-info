# PATTERN (beats 20-24): a songket - gold thread on dark silk. Every motif is a rule over the weave grid; each kick runs the next rule.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
import numpy as np
from mask import ROWS
G0,G1=276,331;S=reset();setup(S,mblur=False);gworld((.25,.2,.3),.25,(1.,.85,.62),.9);NX,NY=150,112;P=.066;OY=10
cl_=M('silk',(.085,.012,.045),.62,sheen=.6,spec=.3);T=cl_.node_tree;ck=T.nodes.new('ShaderNodeTexWave');ck.inputs['Scale'].default_value=1/P*.5;ck.bands_direction='Y';c2=T.nodes.new('ShaderNodeTexWave');c2.inputs['Scale'].default_value=1/P*.5;c2.bands_direction='X';mx=T.nodes.new('ShaderNodeMath');mx.operation='MAXIMUM'
tc=T.nodes.new('ShaderNodeTexCoord');bp=T.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.5;bp.inputs['Distance'].default_value=.01
T.links.new(tc.outputs['Object'],ck.inputs['Vector']);T.links.new(tc.outputs['Object'],c2.inputs['Vector']);T.links.new(ck.outputs['Fac'],mx.inputs[0]);T.links.new(c2.outputs['Fac'],mx.inputs[1]);T.links.new(mx.outputs[0],bp.inputs['Height']);T.links.new(bp.outputs['Normal'],T.nodes['Principled BSDF'].inputs['Normal'])
setm(plane(80),cl_);sun((.80,-.30,-.42),4.4,1.5,(1.,.84,.62));area((-6,-7,7),(0,0,0),420,12,(.85,.8,1.))
ix,iy=np.meshgrid(np.arange(NX),np.arange(NY));ix=ix.ravel();iy=iy.ravel();cx=(ix-NX/2+.5)*P;cy=(iy-NY/2+.5)*P;N=len(ix)
gold=np.zeros(N,bool);TT=np.full(N,99.)                  # which floats exist, and the beat each one is woven in
def rule(m,t):
    m=m&~gold;gold[m]=True;TT[m]=t[m] if hasattr(t,'__len__') else t
xn=ix/NX;rc=np.abs(ix-NX/2)/(NX/2)
for a,b_ in((3+OY,5+OY),(86+OY,88+OY)):rule((iy>=a)&(iy<=b_),20.55+.4*(xn if a<NY/2 else 1-xn))                       # rule 1: selvedge lines, shuttle left-right then right-left
for a,b_ in((21+OY,22+OY),(69+OY,70+OY)):rule((iy>=a)&(iy<=b_),20.65+.3*(1-xn if a<NY/2 else xn))
for lo,up in((8+OY,18+OY),(73+OY,83+OY)):                                                                             # rule 2: pucuk rebung (bamboo-shoot triangles) growing out from the middle
    k=(iy-lo) if up<NY/2 else (up-iy);ph=np.abs((ix%14)-6.5);rule((iy>=lo)&(iy<=up)&(ph<=k*.62+.5)&~((ph<=k*.62-2.2)&(k>=4)&(k<=8)),20.95+.55*rc)
for lo in(25+OY,60+OY):                                                                                         # rule 3: a chain of small eight-point flowers
    dy=np.abs(iy-(lo+3));dx=np.abs((ix%10)-4.5);rule((dy<=3)&((dx+dy<=3.6)&(dx+dy>=1.2)|(dx<.6)&(dy<=3)|(dy<.5)&(dx<=4)),20.95+.55*(1-rc))
W0=(NX-len(ROWS[0]))//2;R0=32+OY;wm=np.zeros(N,bool)                                                         # rule 4: the word, woven row by row from the bottom
for r,row in enumerate(ROWS[::-1]):
    for c,v in enumerate(row):
        if v=='1':wm[(R0+r)*NX+W0+c]=True
rule(wm,21.92+.62*(iy-R0)/len(ROWS)+.04*np.where(iy%2==0,xn,1-xn))
idx=np.where(gold)[0];n=len(idx);gx=cx[idx];gy=cy[idx];gt=TT[idx];hw,hh=P*.47,P*.36;co=np.zeros((n,8,3))
for k,(dx,dy) in enumerate(((-1,-1),(1,-1),(1,1),(-1,1))):co[:,k,0]=co[:,k+4,0]=gx+dx*hw;co[:,k,1]=co[:,k+4,1]=gy+dy*hh
base=np.arange(n)[:,None]*8;F=np.concatenate([base+np.array(q)[None,:] for q in((4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))])
me=bpy.data.meshes.new('floats');me.from_pydata(co.reshape(-1,3).tolist(),[],F.tolist());ob=bpy.data.objects.new('floats',me);S.collection.objects.link(ob)
gd=M('thread',(.95,.62,.20),.36,metal=1);T=gd.node_tree;wv=T.nodes.new('ShaderNodeTexWave');wv.inputs['Scale'].default_value=1/P*2.5;wv.bands_direction='Y';tc=T.nodes.new('ShaderNodeTexCoord');bp=T.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.6;bp.inputs['Distance'].default_value=.006
T.links.new(tc.outputs['Object'],wv.inputs['Vector']);T.links.new(wv.outputs['Fac'],bp.inputs['Height']);T.links.new(bp.outputs['Normal'],T.nodes['Principled BSDF'].inputs['Normal']);setm(ob,gd)
pp=fpath('chn',G0+1);pc=np.full((N,3),.3,np.float32)                                                    # the last picture, sampled once per thread
if pp:
    im=bpy.data.images.load(pp);iw,ih=im.size;px=np.array(im.pixels[:],dtype=np.float32).reshape(ih,iw,4)[:,:,:3];acc=0
    for dy_ in(.25,.75):
        for dx_ in(.25,.75):acc=acc+px[np.clip(((iy+dy_)/NY*ih).astype(int),0,ih-1),np.clip(((ix+dx_)/NX*iw).astype(int),0,iw-1)]
    pc=acc/4;pc=np.where(pc<.04045,pc/12.92,((pc+.055)/1.055)**2.4)
co2=np.zeros((N,8,3))
for k,(dx,dy) in enumerate(((-1,-1),(1,-1),(1,1),(-1,1))):co2[:,k,0]=co2[:,k+4,0]=cx+dx*P*.5;co2[:,k,1]=co2[:,k+4,1]=cy+dy*P*.5
b2=np.arange(N)[:,None]*8;F2=np.concatenate([b2+np.array(q)[None,:] for q in((4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))]);m2=bpy.data.meshes.new('pic');m2.from_pydata(co2.reshape(-1,3).tolist(),[],F2.tolist());o2=bpy.data.objects.new('pic',m2);S.collection.objects.link(o2)
ca=m2.color_attributes.new('Col','FLOAT_COLOR','POINT');ca.data.foreach_set('color',np.concatenate([np.repeat(pc,8,axis=0),np.ones((N*8,1),np.float32)],axis=1).ravel())
mp_=bpy.data.materials.new('picm');mp_.use_nodes=True;T=mp_.node_tree;at=T.nodes.new('ShaderNodeAttribute');at.attribute_name='Col';P_=T.nodes['Principled BSDF'];P_.inputs['Roughness'].default_value=.6;P_.inputs['Emission Strength'].default_value=.75;T.links.new(at.outputs['Color'],P_.inputs['Base Color']);T.links.new(at.outputs['Color'],P_.inputs['Emission Color']);setm(o2,mp_)
TS_=20.1+.5*((ix/NX)*.6+(1-iy/NY)*.4)+.06*np.random.default_rng(3).random(N)
dg=gx*.8+gy*.6;rr_=np.hypot(gx,gy);R=.19;B=redball(R);BX=(W0+len(ROWS[0])-NX/2)*P+R+.12;BY=(R0-NY/2)*P+R;cam=camera(60);print('floats',n,flush=True)
def pre(g):
    b=g/SPB;u=np.clip((b-gt)/.10,0,1);h=.020*u*u*(3-2*u)
    for t,fn in((22.75,lambda:np.exp(-((dg-(-6+12*(b-22.75)/.7))/.5)**2)),(23.5,lambda:np.exp(-((rr_-7.5*(b-23.5)/.6)/.45)**2))):
        if 0<b-t<1.:h=h+.035*fn()*(h>.001)
    co[:,4:,2]=np.where(h>.0005,h,-.012)[:,None];co[:,:4,2]=-.02;me.vertices.foreach_set('co',co.ravel());me.update()
    u2=np.clip((b-TS_)/.16,0,1);h2=.024*(1-u2*u2*(3-2*u2));co2[:,4:,2]=np.where(h2>.0006,h2,-.015)[:,None];co2[:,:4,2]=-.02;m2.vertices.foreach_set('co',co2.ravel());m2.update();P_.inputs['Emission Strength'].default_value=.75
    B.location=(BX,BY,R+2.4*(1-cl((b-19.85)/.35))**2+.3*hop((b-20.2)/.3)+2.8*cl((b-23.72)/.28)**2);v=sm((b-20)/4);q=sm((b-20.04)/.85);camblend(cam,(0,0,NX*P*60/36+.024),QDOWN,orbit((0,-.05,0),14.6-1.6*v,-10+18*v,50+8*v),(0,-.05,0),q,radians(-3+5*v))
print('BUILT s7',round(time.time()-T0,1),flush=True);render(S,G0,G1,pre,'weave',mpost=20)
