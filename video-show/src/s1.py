# TITLE (beats 0-4) and END (beats 32-35): sunlit plaster, window light, thin wide-tracked sans rising out of the wall.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
def build(G0,G1,lines,groups,close):
    S=reset();setup(S);R=.17;GZ=16.;WT=6.4;XT=-3.2;d=Vector((cos(radians(44))*cos(radians(-31.5)),cos(radians(44))*sin(radians(-31.5)),-sin(radians(44))))
    setm(plane(600),M('wall',(.60,.50,.40),.92,bump=(150,.22),spec=.15));world((.03,.027,.027),1.);ML=M('let',(.66,.56,.46),.85,bump=(240,.12),spec=.15)
    sn=sun(d,6.5,.7,(1.,.80,.58));fl=area((5,-7,7),(0,0,0),700,14,(.80,.74,.78));bg=bpy.context.scene.world.node_tree.nodes['Background'];y=1.0;ST=[];Ls=[]
    for txt in lines:
        o=text(txt,'Jost-400.ttf',1.,.13,.014,trk=1.24,width=WT);lo,hi=bbl(o);cap=capH('Jost-400.ttf')*o.data.vertices[0].co.length*0+0  # placeholder
        o.location=(XT-lo[0],y-hi[1],-lo[2]);only(o);bpy.ops.object.transform_apply(location=True);setm(o,ML);L=split(o,(.5,0,0));Ls.append(L);y=y-(hi[1]-lo[1])-.34;bot=y+.34
    top=1.0;TC=(top+bot)/2;ev={}
    for (li,a,b_,t) in groups:
        for i,o in enumerate(Ls[li][a:b_]):ev[o.name]=t+.045*i
    B=redball(R);BX=(XT+WT+R+.12,bot+R);cam=camera(85)
    def pl(sx,sy):
        o=plane(1,sx=sx,sy=sy);o.visible_camera=False;o.visible_glossy=False;return o
    BIG=700;GT,GB,GL,GR,MV,MH=pl(BIG,BIG),pl(BIG,BIG),pl(BIG,BIG),pl(BIG,BIG),pl(.11,BIG),pl(BIG,.11);sh=Vector((d.x,d.y,0))*(GZ/d.z);H=BIG/2
    for g in range(G0-6,G1+6):
        b=g/SPB
        for L in Ls:
            for o in L:
                T=o.dimensions.z+.03;t=ev.get(o.name);u=1. if t is None else (b-(t-.10))/.36;o.location.z=-T*(1-back(u,1.15)) if u>0 else -T;key(o,g,'location')
        c=close(b);fl.data.energy=700*(1-c)**2;fl.data.keyframe_insert('energy',frame=g);bg.inputs[1].default_value=(1-c)**2;bg.inputs[1].keyframe_insert('default_value',frame=g);sn.data.energy=6.5*(1-cl((c-.8)/.2));sn.data.keyframe_insert('energy',frame=g);l,r,bt,tp=XT-.35-(XT-.35-.2)*c*0+((.0-(XT-.35))*c),XT+WT+.75-((XT+WT+.75)-.0)*c,bot-.7,top+.45;cy=(bt+tp)/2
        for o,p in((GT,(0,tp+H,GZ)),(GB,(0,bt-H,GZ)),(GL,(l-H,cy,GZ)),(GR,(r+H,cy,GZ)),(MV,((l+r)/2,cy,GZ+.01)),(MH,(0,cy+.02,GZ+.01))):o.location=Vector(p)+sh;key(o,g,'location')
        bs,be=G0/SPB,min(G1/SPB,35.);B.location=(BX[0],BX[1],R+(3.2*cl((b-(be-.5))/.5)**2 if G0==0 else 2.6*(1-cl((b-bs+.15)/.35))**2+.4*hop((b-bs-.2)/.4)));key(B,g,'location')
        look(cam,(.3,TC-4.2+.2*sm((b-bs)/4),19.8-1.1*cl((b-bs)/4)),(.2,TC,0));key(cam,g)
    print('BUILT s1',G0,round(time.time()-T0,1),flush=True);return render(S,G0,G1,tag='title' if G0==0 else 'end')
if want(0,55,'title'):build(0,55,('THIS VIDEO','I\u2019LL SHOW YOU'),[(0,0,9,0),(1,0,4,1),(1,4,8,2),(1,8,11,2.75)],lambda b:0.)
if want(441,474,'end'):build(441,474,('ALL THAT IN','16 SECONDS'),[],lambda b:sm((b-33.0)/1.15))
