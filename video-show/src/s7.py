# PATTERN (beats 24-28): a field of 5760 pegs. The word is just one more rule the field follows; each kick runs a different one.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
import numpy as np
from mask import ROWS
G0,G1=331,386;S=reset();setup(S,mblur=False);world((.75,.85,1.),.22);NX,NY=len(ROWS[0]),len(ROWS);P=.075;hw=.031
sun((.75,-.25,-.50),5.2,1.2,(1.,.86,.66));area((6,-6,6),(0,0,0),500,10,(.8,.9,1.))
ix,iy=np.meshgrid(np.arange(NX),np.arange(NY));ix=ix.ravel();iy=iy.ravel();cx=(ix-NX/2+.5)*P;cy=(iy-NY/2+.5)*P;N=len(ix);mask=np.array([[int(c) for c in r] for r in ROWS[::-1]],float).ravel()
co=np.zeros((N,8,3));
for k,(dx,dy) in enumerate(((-1,-1),(1,-1),(1,1),(-1,1))):co[:,k,0]=co[:,k+4,0]=cx+dx*hw;co[:,k,1]=co[:,k+4,1]=cy+dy*hw
base=np.arange(N)[:,None]*8;F=np.concatenate([base+np.array(q)[None,:] for q in((4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))])
me=bpy.data.meshes.new('pegs');me.from_pydata(co.reshape(-1,3).tolist(),[],F.tolist());ob=bpy.data.objects.new('pegs',me);S.collection.objects.link(ob);mt=M('sage',(.30,.40,.30),.85,spec=.2);T_=mt.node_tree;ge=T_.nodes.new('ShaderNodeNewGeometry');sx=T_.nodes.new('ShaderNodeSeparateXYZ');mr=T_.nodes.new('ShaderNodeMapRange');mr.inputs[1].default_value=.07;mr.inputs[2].default_value=.28
rp=T_.nodes.new('ShaderNodeValToRGB');rp.color_ramp.elements[0].color=(.20,.30,.21,1);rp.color_ramp.elements[1].color=(.86,.83,.70,1);T_.links.new(ge.outputs['Position'],sx.inputs[0]);T_.links.new(sx.outputs['Z'],mr.inputs[0]);T_.links.new(mr.outputs[0],rp.inputs[0]);T_.links.new(rp.outputs[0],T_.nodes['Principled BSDF'].inputs['Base Color']);setm(ob,mt);setm(plane(60,(0,0,.02)),M('base',(.16,.22,.17),.9))
r=np.hypot(cx,cy);dg=cx*.8+cy*.6
def height(b):
    rv=np.clip(((b-23.85)*8.5-r)/1.3,0,1);rv=rv*rv*(3-2*rv);h=.24*mask*rv
    u=(b-25)/.9
    if 0<u<1.25:h=h+.24*np.exp(-((dg-(-6.5+13*u))/.6)**2)
    u=(b-26)/.7
    if 0<u<1.3:h=h+.22*np.exp(-((r-6.5*u)/.45)**2)
    h=h+.13*nodf((b-26.75)/.6)*((ix+iy)%2)
    u=b-27.5
    if u>0:h=h+.18*np.sin(np.clip(u*5.5-(1-iy/NY)*2.6,0,1)*np.pi)**2
    return h
R=.2;B=redball(R);bi=int(np.argmin((cx-3.62)**2+(cy+1.0)**2));cam=camera(60)
def pre(g):
    b=g/SPB;h=height(b);co[:,4:,2]=(.05+h)[:,None];me.vertices.foreach_set('co',co.ravel());me.update()
    B.location=(cx[bi],cy[bi],.05+h[bi]+R+2.4*(1-cl((b-23.85)/.35))**2+2.8*cl((b-27.72)/.28)**2);u=sm((b-24)/4);look(cam,orbit((.1,-.1,.1),14.8-.7*u,-7+14*u,56),(.1,-.1,.1),radians(-2+4*u))
print('BUILT s7',round(time.time()-T0,1),flush=True);render(S,G0,G1,pre)
