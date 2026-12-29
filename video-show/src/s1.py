# TITLE (beats 0-4) and END (beats 32-35): sunlit plaster, window light, thin wide-tracked sans rising out of the wall.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
def build(G0,G1,lines,groups,close):
    TITLE=G0==0
    S=reset();setup(S);R=.17;GZ=16.;WT=6.4;XT=-3.2;d=Vector((cos(radians(44))*cos(radians(-31.5)),cos(radians(44))*sin(radians(-31.5)),-sin(radians(44))))
    setm(plane(600),M('wall',(.60,.50,.40),.92,bump=(150,.22),spec=.15));world((.03,.027,.027),1.);ML=M('let',(.66,.56,.46),.85,bump=(240,.12),spec=.15)
    sn=sun(d,6.5,.7,(1.,.80,.58));fl=area((5,-7,7),(0,0,0),700,14,(.80,.74,.78));bg=bpy.context.scene.world.node_tree.nodes['Background'];YT=1.0 if TITLE else .12;y=YT;ST=[];Ls=[]
    for txt in lines:
        o=text(txt,'Jost-400.ttf',1.,.13,.014,trk=1.24,width=WT);lo,hi=bbl(o);cap=capH('Jost-400.ttf')*o.data.vertices[0].co.length*0+0  # placeholder
        o.location=(XT-lo[0],y-hi[1],-lo[2]);only(o);bpy.ops.object.transform_apply(location=True);setm(o,ML);L=split(o,(.5,0,0));Ls.append(L);y=y-(hi[1]-lo[1])-.34;bot=y+.34
    top=YT;TC=(top+bot)/2;ev={};PR=[]
    if not TITLE:
        top=3.2;TC=(top+bot)/2+.15;PW=1.42;PH=PW*.75;WHT=M('card',(.8,.78,.74),.8)
        for i,(tg_,fr) in enumerate((('title',50),('form',84),('grav',160),('usa',186),('fra',216),('jpn',243),('chn',272),('weave',326),('order',381),('angle',None))):
            c_=Vector(((i%5-2)*1.59,2.56-(i//5)*1.2,0));setm(prism(rr(PW+.08,PH+.08,.012,2),.012,c_),WHT);q_=quad(-PW/2,-PH/2,PW/2,PH/2);q_.location=c_+Vector((0,0,.014));m_,t_=pipmat(emit=.55,rough=.6);setm(q_,m_);PR.append((m_,t_,tg_,fr))
        EA=c_+Vector((0,0,.014+PW*85/36));TA=c_+Vector((0,1e-3,.014))
    for (li,a,b_,t) in groups:
        for i,o in enumerate(Ls[li][a:b_]):ev[o.name]=t+.045*i
    B=redball(R);BX=(XT+WT+R+.12,bot+R);cam=camera(85)
    if TITLE:                                             # ball = glass marble holding the next scene
        pm,ptx=pipmat(emit=1.5,rough=.1,window=True,coat=1)
        setm(B,pm);P_=pm.node_tree.nodes['Principled BSDF'];MXN=pm.node_tree.nodes.new('ShaderNodeMix');MXN.data_type='RGBA';MXN.inputs[6].default_value=(.36,.02,.015,1);pm.node_tree.links.new(ptx.outputs['Color'],MXN.inputs[7]);pm.node_tree.links.new(MXN.outputs[2],P_.inputs['Base Color']);pm.node_tree.links.new(MXN.outputs[2],P_.inputs['Emission Color'])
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
        bs,be=G0/SPB,min(G1/SPB,35.);B.location=(BX[0],BX[1],R+(0. if G0==0 else 2.6*(1-cl((b-bs+.15)/.35))**2+.4*hop((b-bs-.2)/.4)));key(B,g,'location')
        e0,t0=Vector((.3,TC-4.2+.2*sm((b-bs)/4),19.8-1.1*cl((b-bs)/4))),Vector((.2,TC,0))
        if not TITLE:
            camblend(cam,EA,QDOWN,e0,t0,sm((b-32.0)/.95));key(cam,g);continue
        if TITLE:v=cl((b-3.2)/.8)**2.4;e0=lerp(e0,(BX[0],BX[1]-.02,R+.52),v);t0=lerp(t0,(BX[0],BX[1],R),sm(cl((b-3.0)/.7)))
        look(cam,e0,t0);key(cam,g)
    print('BUILT s1',G0,round(time.time()-T0,1),flush=True);
    def pre(g):
        for m_,t_,tg_,fr in PR:pipset(t_,tg_,g if fr is None else fr);pipemit(m_,.55*(1-close(g/SPB))**2)
        if TITLE:b=g/SPB;f=sm((b-3.05)/.5);MXN.inputs[0].default_value=f;pipemit(pm,1.5*f);pipset(ptx,'form',g)
    return render(S,G0,G1,pre,tag='title' if G0==0 else 'end')
PART=os.environ.get('PART','title')
if PART=='title' and want(0,55,'title'):build(0,55,('THIS VIDEO','I\u2019LL SHOW YOU'),[(0,0,9,0),(1,0,4,1),(1,4,8,2),(1,8,11,2.75)],lambda b:0.)
if PART=='end' and want(441,474,'end'):build(441,474,('ALL THAT IN','16 SECONDS'),[],lambda b:sm((b-33.0)/1.15))
