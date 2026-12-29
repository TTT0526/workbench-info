# STYLE, part 1 (beats 12-16): AMERICAN roadside marquee with chasing bulbs, then a PARISIAN enamel street plaque swinging on one screw.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
def star(R,loc,th=.03):
    return prism([((R if k%2==0 else R*.42)*cos(pi/2+pi*k/5),(R if k%2==0 else R*.42)*sin(pi/2+pi*k/5)) for k in range(10)],th,loc)
def american(G0=165,G1=193):
    S=reset();setup(S,view='AgX - Base Contrast');world((.004,.008,.026),1.);setm(plane(90),M('night',(.012,.03,.07),.62,bump=(5,.25)))
    CH=M('chrome',(.82,.80,.76),.22,metal=1);CR=M('cream',(.80,.70,.50),.38,coat=.4);RD=M('red',(.50,.02,.02),.3,coat=.8);BL=M('blue',(.02,.07,.32),.3,coat=.8)
    setm(prism(rr(8.0,4.5,.6),.14),CH);setm(prism(rr(7.6,4.1,.45),.24),CR)
    w=text('STYLE','Bungee-Regular.ttf',1.,.24,.02,width=4.9);lo,hi=bbl(w);w.location=(-(lo[0]+hi[0])/2-.2,-(lo[1]+hi[1])/2-.05,.24-lo[2]);setm(w,RD);wx=(hi[0]-lo[0])/2-.2;wy=-(hi[1]-lo[1])/2-.05
    c=text('ALL-AMERICAN','Bungee-Regular.ttf',.26,.05,.004,trk=1.12);lo,hi=bbl(c);cw=hi[0]-lo[0];c.location=(-(lo[0]+hi[0])/2,1.12-lo[1],.24);setm(c,BL)
    for sx in(-1,1):
        for k in range(3):setm(star(.17,(sx*(cw/2+.42+k*.46),1.25,.24)),RD if k%2 else BL)
    n=text('OPEN  24  HOURS','Monoton-Regular.ttf',.30,.05,.008,trk=1.02);lo,hi=bbl(n);n.location=(-(lo[0]+hi[0])/2,-1.62-lo[1],.26);NE=M('neon',(0,0,0),.4,emit=((1.,.10,.22),0.));setm(n,NE)
    BM=[M('b%d'%i,(.9,.8,.6),.3,emit=((1.,.56,.20),1.)) for i in range(3)]
    for i,(x,y) in enumerate(along(rr(7.02,3.52,.2),.335)):setm(sphere(.088,(x,y,.30)),BM[i%3])
    B=sphere(.21,(wx+.34,wy+.21,.45));BB=M('bulb',(.5,.02,.02),.25,coat=1,emit=((1.,.05,.03),0.));setm(B,BB)
    key_=area((-3,-5,9),(0,0,0),0,6,(1.,.90,.78));area((6,5,7),(0,0,0),120,10,(.5,.65,1.));area((-2,-9,6),(0,0,1.5),700,3,(1.,.95,.9));cam=camera(50)
    ZS=.78;SW=9.4;SH=SW*.75;sme=bpy.data.meshes.new('sheet');sme.from_pydata([(-SW/2,-SH/2-.05,ZS),(SW/2,-SH/2-.05,ZS),(SW/2,SH/2-.05,ZS),(-SW/2,SH/2-.05,ZS)],[],[(0,1,2,3)]);suv=sme.uv_layers.new(name='UVMap');sob=bpy.data.objects.new('sheet',sme);S.collection.objects.link(sob);pm,ptx=pipmat(emit=.9,rough=.6);setm(sob,pm)
    RB=M('rubber',(.012,.012,.014),.7);WW=M('wall',(.85,.84,.8),.5);Rt=1.47;cart=empty((0,-.05,ZS+Rt));cart.rotation_euler=(pi/2,0,0);spin=empty((0,0,0),cart);PT=[setm(torus(1.0,.42),RB)]
    for k in range(40):
        a=2*pi*k/40;bpy.ops.mesh.primitive_cube_add(size=1,location=(1.43*cos(a),1.43*sin(a),0));o=bpy.context.object;o.scale=(.07,.13,.74);o.rotation_euler=(0,0,a+(.35 if k%2 else -.35)*0);setm(o,RB);PT.append(o)
    for sz in(-1,1):
        o=torus(.80,.10,(0,0,sz*.33));o.scale=(1,1,.3);setm(o,WW);PT.append(o);bpy.ops.mesh.primitive_uv_sphere_add(radius=.60,location=(0,0,sz*.26));o=bpy.context.object;o.scale=(1,1,.22);bpy.ops.object.shade_smooth();setm(o,CH);PT.append(o)
    for o in PT:o.parent=spin
    XT=lambda b:-7.4+14.8*cl((b-12.02)/.76);E0=Vector((0,-.05,ZS+SW*50/36))
    for g in range(G0-6,G1+22):
        x=XT(g/SPB);cart.location=(x,-.05,ZS+Rt);spin.rotation_euler=(0,0,-x/Rt);key(cart,g,'location');key(spin,g,'rotation_euler')
    def pre(g):
        b=g/SPB;on=b>=13;k=int(round(g-13*SPB));fl=1. if not on else (.25 if k==1 else .6 if k==3 else 1.);ph=int(b*4)%3
        w_=1.;x=max(min(XT(b),SW/2),-SW/2);u0=(x+SW/2)/SW;sme.vertices[0].co.x=sme.vertices[3].co.x=x;suv.data[0].uv=(u0,0);suv.data[1].uv=(1,0);suv.data[2].uv=(1,1);suv.data[3].uv=(u0,1);sme.update();sob.hide_render=x>=SW/2-.01;pipset(ptx,'grav',g)
        for i,m in enumerate(BM):emis(m).default_value=(34.*fl if on else (30. if i==ph else .8)*w_)
        emis(NE).default_value=22.*fl if on else .15*w_;emis(BB).default_value=9.*fl if on else 0.;key_.data.energy=900*fl if on else 0.
        u=cl((b-12)/2);camblend(cam,E0,QDOWN,orbit((0,-.05,0),16.5-3.3*eo(u*1.4)-.4*eo((b-13)/.3),-34+30*sm(u),48+17*sm(u)),(0,-.05,0),sm((b-12.04)/.9),radians(7-6*u))
    print('BUILT american',flush=True);return render(S,G0,G1,pre,'usa',mpost=18)
def french(G0=193,G1=221):
    S=reset();setup(S);world((.70,.82,1.),.40);m=M('stone',(.72,.66,.55),.9,bump=(34,.18),spec=.2);T=m.node_tree;br=T.nodes.new('ShaderNodeTexBrick');tc=T.nodes.new('ShaderNodeTexCoord');mp=T.nodes.new('ShaderNodeMapping');mp.inputs['Location'].default_value=(1.1,.9,0)
    br.inputs['Scale'].default_value=1.;br.inputs['Mortar Size'].default_value=.018;br.inputs['Brick Width'].default_value=4.6;br.inputs['Row Height'].default_value=2.1;br.inputs['Mortar Smooth'].default_value=.6;br.inputs['Color1'].default_value=(.74,.68,.57,1);br.inputs['Color2'].default_value=(.69,.63,.52,1);br.inputs['Mortar'].default_value=(.40,.36,.30,1)
    bp=T.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.9;bp.inputs['Distance'].default_value=.06;iv=T.nodes.new('ShaderNodeMath');iv.operation='SUBTRACT';iv.inputs[0].default_value=1.;P_=T.nodes['Principled BSDF']
    T.links.new(tc.outputs['Object'],mp.inputs[0]);T.links.new(mp.outputs[0],br.inputs['Vector']);T.links.new(br.outputs['Color'],P_.inputs['Base Color']);T.links.new(br.outputs['Fac'],iv.inputs[1]);T.links.new(iv.outputs[0],bp.inputs['Height']);T.links.new(bp.outputs['Normal'],P_.inputs['Normal'])
    setm(plane(90),m);sun((.52,-.40,-.76),4.2,1.6,(1.,.90,.74));area((6,-6,8),(0,0,0),500,12,(.8,.88,1.))
    GN=M('green',(.015,.13,.07),.25,coat=.8);BL=M('cobalt',(.012,.05,.36),.16,coat=1);WH=M('white',(.88,.87,.82),.3,coat=.5);CH=M('screw',(.7,.7,.68),.3,metal=1);RD=M('dot',(.42,.02,.015),.18,coat=1)
    W_,H_=5.7,3.0;PV=Vector((-W_/2+.24,H_/2-.24,0));piv=bpy.data.objects.new('piv',None);S.collection.objects.link(piv);piv.location=PV;parts=[]
    tab=lambda r:[(r*cos(pi*k/32),H_/2-.05+r*sin(pi*k/32)) for k in range(33)]
    parts.append(setm(prism(rr(W_,H_,.22),.07),GN));parts.append(setm(prism(tab(.74),.07),GN));parts.append(setm(prism(rr(W_-.3,H_-.3,.12),.11),BL));parts.append(setm(prism(tab(.60),.11),BL))
    def put(t,cap,y,fn='BebasNeue-Regular.ttf',trk=1.08,x=0.):
        o=text(t,fn,cap,.035,.005,trk=trk);lo,hi=bbl(o);o.location=(x-(lo[0]+hi[0])/2,y-lo[1],.11);setm(o,WH);parts.append(o);return hi[0]-lo[0]
    put('16',.30,H_/2+.06,x=-.07);put('e',.16,H_/2+.22,x=.19);put('RUE DU',.44,.56,trk=1.3);ww=put('STYLE',1.16,-.98,trk=1.12,x=-.14)
    d=sphere(.15,(ww/2+.12,-.98+.15,.16));setm(d,RD);parts.append(d);SC=[]
    for i,(sx,sy) in enumerate(((-1,1),(1,1),(1,-1),(-1,-1))):
        bpy.ops.mesh.primitive_cylinder_add(radius=.062,depth=.05,location=(sx*(W_/2-.24),sy*(H_/2-.24),.13));s_=bpy.context.object;setm(s_,CH);parts.append(s_);SC.append(s_)
    for o in parts:o.parent=piv;o.location=Vector(o.location)-PV
    cam=camera(60);TS=[None,15.25,15.5,15.75]
    ZS=.42;SW=8.2;SH=SW*.75;UC=.47;pm,ptx=pipmat(emit=.42,rough=.6,back=(.8,.8,.78));E0=Vector((0,.1,ZS+SW*60/36));XC=(UC-.5)*SW;Y0=.1-SH/2
    PL=piece(((0,0),(UC,0),(UC,1),(0,1)),SW,SH,(0,.1),ZS);PR_=piece(((UC,0),(1,0),(1,1),(UC,1)),SW,SH,(0,.1),ZS);setm(PL,pm);setm(PR_,pm);C0=[Vector(PL.location),Vector(PR_.location)]
    ST=M('steel',(.78,.79,.80),.2,metal=1);BK=M('grip',(.03,.03,.035),.35,coat=.6);GDm=M('brassp',(.9,.62,.22),.3,metal=1);sc=empty((XC,Y0-3,ZS+.06));HV=[]
    for sx in(1,-1):
        h=empty((0,0,.02 if sx>0 else .055),sc);bl=prism([(0,-.2),(.21*sx,-.12),(.07*sx,2.5),(0,2.58)][::sx],.03);setm(bl,ST);bl.parent=h;sk=bars([((0,-.2),(-.5*sx,-1.35))],.13,.03);setm(sk,ST);sk.parent=h
        rg=torus(.42,.085,(-.72*sx,-1.78,.015),40);rg.scale=(1,1.3,1);setm(rg,BK);rg.parent=h;HV.append((h,sx))
    pv=disc(.07,(0,0,.09),24,.02);setm(pv,GDm);pv.parent=sc
    for g in range(G0-6,G1+22):
        b=g/SPB;c_=cl((b-14.02)/.52);yc=Y0+SH*1.1*c_;sp=cl((b-14.5)/.55)**2
        for o,c0,sg in((PL,C0[0],-1),(PR_,C0[1],1)):
            a=sg*-radians(2.4)*c_;p=Vector((XC,yc,ZS));r_=Vector(c0)-p;o.rotation_euler=(0,0,a+sg*-.35*sp);o.location=p+Vector((r_.x*cos(a)-r_.y*sin(a),r_.x*sin(a)+r_.y*cos(a),0))+Vector((sg*7.5*sp,-1.5*sp,0));key(o,g,'location','rotation_euler')
        sc.location=(XC,yc-1.0+7*cl((b-14.54)/.3)**2,ZS+.06);key(sc,g,'location');ph=radians(3+15*abs(sin(pi*c_*3.5))) if c_<1 else radians(3)
        for h,sx in HV:h.rotation_euler=(0,0,-sx*ph);key(h,g,'rotation_euler')
        t=max(b-14.45,0);th=-radians(30)*math.exp(-2.3*t)*cos(5.2*t)+sum(radians(.7)*math.exp(-(b-q)*9)*sin((b-q)*30) for q in TS[1:] if b>=q);piv.rotation_euler=(0,0,th if b>=14.45 else -radians(30));key(piv,g,'rotation_euler')
        for s_,q in zip(SC,TS):
            v=1. if q is None else back((b-q+.04)/.16,2.2) if b>q-.04 else 0.;s_.scale=(v,v,v);key(s_,g,'scale')
        u=cl((b-14)/2);v=sm((b-14.3)/.95);camblend(cam,E0,QDOWN,orbit((.0,.1,0),12.9-.7*sm(u),14-8*u,66),(0,.1,0),v);key(cam,g)
    print('BUILT french',flush=True);return render(S,G0,G1,lambda g:pipset(ptx,'usa',g),'fra',mpost=18)
for f,(a,b),t in((american,(165,193),'usa'),(french,(193,221),'fra')):
    if want(a,b,t,4,18) and f() is False:break
