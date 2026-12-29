# STYLE (beats 12-16): the same five letters in four art directions - blueprint, neon, letterpress, then a typeface roulette on the snare roll.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
def blueprint(G0=165,G1=179):
    S=reset();setup(S,mblur=False);S.view_settings.view_transform='Standard';S.view_settings.look='None';world((0,0,0),0.)
    E=lambda n,c,s=1.:M(n,(0,0,0),1.,emit=(c,s));setm(plane(60),E('bg',(.012,.055,.22)));LN=E('ln',(.05,.16,.42));L2=E('l2',(.09,.26,.60));WH=E('wh',(.92,.96,1.));CY=E('cy',(.35,.70,1.));RD=E('rd',(1.,.10,.08))
    for i in range(-24,25):
        m=L2 if i%4==0 else LN;w=.014 if i%4==0 else .007;setm(plane(1,(i*.5,0,.001),w,40),m);setm(plane(1,(0,i*.5,.001),40,w),m)
    o=text('STYLE','Syne-800.ttf',1.35,0,0,trk=1.05,fill=False,to='CURVE',res=24,width=5.4);o.data.bevel_depth=.013;o.data.bevel_resolution=2;lo,hi=bbl(o);o.location=(-(lo[0]+hi[0])/2-.3,-(lo[1]+hi[1])/2,.02);setm(o,WH);wd=hi[0]-lo[0];x0,x1=-wd/2-.3,wd/2-.3;y0,y1=-(hi[1]-lo[1])/2,(hi[1]-lo[1])/2
    def seg(a,b,m=CY,w=.011):
        a,b=Vector(a),Vector(b);c=(a+b)/2;L=(b-a).length;p=plane(1,(c.x,c.y,.015),L,w);p.rotation_euler=(0,0,math.atan2(b.y-a.y,b.x-a.x));setm(p,m)
    for a,b in(((x0,y0-.55),(x1,y0-.55)),((x0,y0-.68),(x0,y0-.42)),((x1,y0-.68),(x1,y0-.42)),((x0-.5,y0),(x0-.5,y1)),((x0-.62,y0),(x0-.38,y0)),((x0-.62,y1),(x0-.38,y1)),((x0-.3,y1),(x1+.9,y1)),((x0-.3,y0),(x1+.9,y0))):seg(a,b)
    def lab(t,x,y,c=.13,m=CY):q=text(t,'SpaceMono-Bold.ttf',c,0,0);lo,hi=bbl(q);q.location=(x-lo[0],y-lo[1],.02);setm(q,m)
    lab('5 GLYPHS  /  W 1:4.2',x0,y0-.85);lab('CAP 135',x0-1.55,-.06);lab('FIG. 04  STYLE',x0,y1+.35,.15,WH);lab('SCALE 1:1',x1-1.0,y1+.35)
    def ring(c,r,m=CY,bd=.009):
        bpy.ops.curve.primitive_bezier_circle_add(radius=r,location=(c[0],c[1],.02));q=bpy.context.object;q.data.bevel_depth=bd;q.data.resolution_u=32;setm(q,m);return q
    BP=(x1+.42,y0+.2);ring(BP,.2,RD,.016);seg((BP[0]-.38,BP[1]),(BP[0]+.38,BP[1]),RD,.008);seg((BP[0],BP[1]-.38),(BP[0],BP[1]+.38),RD,.008);ring((x0+.55,0),.95);ring((0-.3,0),1.25)
    cam=camera(ortho=9.4)
    def pre(g):
        b=g/SPB;o.data.bevel_factor_end=sm((b-11.95)/.6);cam.data.ortho_scale=8.0-.45*cl((b-12)/1.);look(cam,(0,0,10),(0,0,0),radians(-2+2.5*cl(b-12)))
    print('BUILT blueprint',flush=True);return render(S,G0,G1,pre)
def neon(G0=179,G1=193):
    S=reset();setup(S,mblur=False,view='AgX - Base Contrast');world((0,0,0),0.);setm(plane(60),M('wall',(.025,.022,.03),.38,bump=(30,.15)))
    o=text('STYLE','Monoton-Regular.ttf',1.3,.06,.01,trk=1.02,width=5.0);lo,hi=bbl(o);o.location=(-(lo[0]+hi[0])/2-.25,-(lo[1]+hi[1])/2,.16);m=M('neon',(0,0,0),.4,emit=((1.,.06,.14),22.));setm(o,m);em=m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
    B=sphere(.2,((hi[0]-lo[0])/2+.05,-(hi[1]-lo[1])/2+.2,.36));mb=M('nb',(0,0,0),.4,emit=((1.,.06,.14),22.));setm(B,mb);eb=mb.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'];cam=camera(50)
    def pre(g):
        k=g-G0;v=22.*(0. if k==1 else .35 if k==3 else 1.);em.default_value=v;eb.default_value=v;u=cl((g-G0)/14);look(cam,(0,-3.4,12.2-.6*u),(.1,.05,0),radians(3))
    print('BUILT neon',flush=True);return render(S,G0,G1,pre)
def press(G0=193,G1=207):
    S=reset();setup(S,mblur=False);world((.9,.9,1.),.25);setm(plane(60),M('paper',(.80,.77,.70),.92,bump=(380,.35),spec=.1));K=M('ink',(.02,.02,.024),.32)
    area((-6,3,4),(0,0,0),1500,5,(1.,.94,.86));area((5,-5,6),(0,0,0),250,8)
    o=text('Style','Bodoni-700.ttf',1.55,.012,.003,res=20,width=3.9);lo,hi=bbl(o);o.location=(-(lo[0]+hi[0])/2-.2,-(lo[1]+hi[1])/2+.1,.006-lo[2]);setm(o,K);wd=hi[0]-lo[0];ht=hi[1]-lo[1]
    for y,w in((ht/2+.55,.02),(ht/2+.48,.006),(-ht/2-.42,.006),(-ht/2-.49,.02)):setm(plane(1,(-.2,y+.1,.004),wd+1.2,w),K)
    for t,x,y,c in(('N\u00b0 04',-wd/2-.8,ht/2+.82,.15),('THE TYPE ISSUE',wd/2-1.75,ht/2+.82,.15),('SET IN BODONI  \u2014  PRINTED ONCE',-wd/2-.8,-ht/2-.82,.12)):
        q=text(t,'Jost-400.ttf',c,.004,0,trk=1.3);l2,h2=bbl(q);q.location=(x-l2[0],y-l2[1],.004);setm(q,K)
    B=redball(.2);B.location=(wd/2+.12,-ht/2+.3+.1,.2);cam=camera(85)
    def pre(g):u=cl((g-G0)/14);look(cam,(.2,-2.6,13.2-.6*u),(-.05,.1,0),radians(-1.5))
    print('BUILT press',flush=True);return render(S,G0,G1,pre)
def roulette(G0=207,G1=221):
    S=reset();setup(S,mblur=False);world((.03,.027,.027),1.);setm(plane(60),M('wall',(.60,.50,.40),.92,bump=(150,.22),spec=.15));ML=M('let',(.66,.56,.46),.85,bump=(240,.12),spec=.15)
    sun((.617,-.378,-.69),6.5,.7,(1.,.80,.58));area((5,-7,7),(0,0,0),700,14,(.80,.74,.78));W=[]
    for fn in('Anton-Regular.ttf','Bodoni-700.ttf','SpaceMono-Bold.ttf','AbrilFatface-Regular.ttf','Cinzel-800.ttf','AlfaSlabOne-Regular.ttf','Jost-400.ttf'):
        o=text('STYLE',fn,1.,.15,.012,width=5.0);lo,hi=bbl(o);o.location=(-(lo[0]+hi[0])/2-.2,-(lo[1]+hi[1])/2,-lo[2]);setm(o,ML);W.append(o)
    B=redball(.18);B.location=(2.55,-.45,.18);cam=camera(85)
    def pre(g):
        k=min(6,(g-G0)//2)
        for i,o in enumerate(W):o.hide_render=i!=k
        B.location.z=.18+(3.*cl((g-(G1-4))/4)**2);look(cam,(.2,-3.4,15.6),(0,0,0))
    print('BUILT roulette',flush=True);return render(S,G0,G1,pre)
for f,(a,b) in((blueprint,(165,179)),(neon,(179,193)),(press,(193,207)),(roulette,(207,221))):
    if want(a,b) and f() is False:break
