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
    key_=area((-3,-5,9),(0,0,0),0,6,(1.,.90,.78));area((6,5,7),(0,0,0),120,10,(.5,.65,1.));cam=camera(50)
    def pre(g):
        b=g/SPB;on=b>=13;k=int(round(g-13*SPB));fl=1. if not on else (.25 if k==1 else .6 if k==3 else 1.);ph=int(b*4)%3
        for i,m in enumerate(BM):emis(m).default_value=(34.*fl if on else (30. if i==ph else .8))
        emis(NE).default_value=22.*fl if on else .15;emis(BB).default_value=9.*fl if on else 0.;key_.data.energy=900*fl if on else 0.
        u=cl((b-12)/2);look(cam,orbit((0,-.05,0),14.2-1.0*sm(u)-.35*eo((b-13)/.3),-16+9*u,60+5*u),(0,-.05,0),radians(3-2*u))
    print('BUILT american',flush=True);return render(S,G0,G1,pre,'usa')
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
    for g in range(G0-6,G1+6):
        b=g/SPB;t=max(b-14,0);th=-radians(30)*math.exp(-2.3*t)*cos(5.2*t)+sum(radians(.7)*math.exp(-(b-q)*9)*sin((b-q)*30) for q in TS[1:] if b>=q);piv.rotation_euler=(0,0,th if b>=14 else -radians(30));key(piv,g,'rotation_euler')
        for s_,q in zip(SC,TS):
            v=1. if q is None else back((b-q+.04)/.16,2.2) if b>q-.04 else 0.;s_.scale=(v,v,v);key(s_,g,'scale')
        u=cl((b-14)/2);look(cam,orbit((.0,.1,0),12.9-.7*sm(u),14-8*u,66),(0,.1,0));key(cam,g)
    print('BUILT french',flush=True);return render(S,G0,G1,None,'fra')
for f,(a,b),t in((american,(165,193),'usa'),(french,(193,221),'fra')):
    if want(a,b,t) and f() is False:break
