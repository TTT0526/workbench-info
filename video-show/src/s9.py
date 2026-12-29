# STYLE, part 2 (beats 16-20): JAPANESE cut-paper print (washi, sumi, rising sun, seigaiha waves), then CHINESE gold calligraphy on red lacquer under lattice-window light.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
CJK=os.environ.get('CJK',os.path.join(HERE,'cjk'))
def cfont(n):return bpy.data.fonts.load(os.path.join(CJK,n),check_existing=True)
def glyph(ch,fn,h,ext,bev=0.):
    c=bpy.data.curves.new('g','FONT');c.body=ch;c.font=cfont(fn);c.size=1;c.extrude=ext/2;c.bevel_depth=bev;c.bevel_resolution=2;c.resolution_u=10;o=bpy.data.objects.new('g',c);bpy.context.scene.collection.objects.link(o)
    bpy.context.view_layer.update();s=h/max(o.dimensions.y,1e-6);c.size=s;c.extrude=ext/2;only(o);bpy.ops.object.convert(target='MESH');o=bpy.context.object;return place(o,(.5,.5,0))
def japan(G0=221,G1=248):
    S=reset();setup(S);world((1.,.97,.92),.32);setm(plane(80),M('washi',(.80,.75,.64),.95,bump=(70,.3),spec=.1))
    area((-8,4,5.5),(0,0,0),1900,5,(1.,.94,.86));area((6,-6,8),(0,0,0),300,12,(.9,.93,1.))
    RED=M('shu',(.58,.045,.025),.85,bump=(120,.2),spec=.15);INK=M('sumi',(.018,.018,.022),.55,bump=(160,.15));IN=[M('ai%d'%i,c,.85,bump=(120,.2),spec=.15) for i,c in enumerate(((.03,.07,.22),(.07,.14,.33),(.13,.24,.45)))];WH=M('gofun',(.86,.83,.74),.9,bump=(120,.2),spec=.1)
    SUN=disc(1.95,(.95,.62,.012),96,.02);setm(SUN,RED);CH=[]
    for i,ch in enumerate('\u30b9\u30bf\u30a4\u30eb'):
        o=glyph(ch,'YujiSyuku-Regular.ttf',.90,.014);o.location=(-2.75,2.02-i*1.0,.04);setm(o,INK);CH.append(o)
    hk=prism(rr(.58,.58,.06,6),.02,(-3.62,-1.02,.035));setm(hk,RED);hc=glyph('\u578b','YujiSyuku-Regular.ttf',.40,.012);hc.location=(-3.62,-1.02,.056);setm(hc,WH);hc.parent=hk;hc.location=(0,0,.021)
    R_=.56;ROWS=[]
    for r in range(5):
        y=-1.98-r*R_*.5;z=.05+r*.035;L=[[],[]]
        for k in range(-6,7):
            x=k*2*R_+(R_ if r%2 else 0)
            for j,f in enumerate((1.,.80,.60,.40,.20)):
                d=disc(R_*f,(x,y,z+j*.004),40,.004);L[j%2].append(d)
        a=join(L[0]+L[1]);only(a);bpy.ops.object.transform_apply(location=True);a.data.materials.clear();a.data.materials.append(IN[r%3]);a.data.materials.append(WH)
        for p in a.data.polygons:p.material_index=0 if any(abs(a.data.vertices[p.vertices[0]].co.z-(z+j*.004))<.0012 or abs(a.data.vertices[p.vertices[0]].co.z-(z+j*.004+.004))<.0012 for j in(0,2,4)) and not any(abs(a.data.vertices[p.vertices[0]].co.z-(z+j*.004))<.0012 for j in(1,3)) else 1
        ROWS.append((a,y))
    cam=camera(85);w_=20.6*36/85;h_=w_*.75;pm,ptx=pipmat(emit=.6,rough=.7,back=(.80,.76,.66));V0,V1=.80,.20
    PA=piece(((0,V0),(1,V1),(1,1),(0,1)),w_,h_,(0,-.3),.14);PB=piece(((0,0),(1,0),(1,V1),(0,V0)),w_,h_,(0,-.3),.14);setm(PA,pm);setm(PB,pm);CA,CB=Vector(PA.location),Vector(PB.location)
    dv=Vector((w_,(V1-V0)*h_,0)).normalized();nv=Vector((-dv.y,dv.x,0));mid=Vector((0,-.3+((V0+V1)/2-.5)*h_,.22));kt=empty(mid);kt.rotation_euler=(0,0,math.atan2(dv.y,dv.x))
    ST=M('hagane',(.80,.81,.83),.16,metal=1);BK=M('tsuka',(.02,.02,.025),.6);GDm=M('tsuba',(.55,.40,.16),.35,metal=1);n_=40;top=[(7.6*k/n_,.10*sin(pi*k/n_)+.085*(1-(k/n_)**6)) for k in range(n_+1)];botm=[(7.6*k/n_,.10*sin(pi*k/n_)-.085*(1-(k/n_)**6)) for k in range(n_+1)]
    kb=prism(botm+top[::-1],.022);setm(kb,ST);kb.parent=kt;kg=disc(.24,(-.02,0,-.01),28,.045);setm(kg,GDm);kg.parent=kt;kh=bars([((-1.75,0),(-.12,0))],.15,.07,-.02);setm(kh,BK);kh.parent=kt
    for g in range(G0-6,G1+6):
        b=g/SPB;sl=-13+26*cl((b-15.97)/.26);kt.location=mid+dv*(sl-3.8);key(kt,g,'location');sp=.22*eo((b-16.1)/.3)+11*cl((b-16.4)/.5)**2
        PA.location=CA+nv*sp+dv*sp*.35;PB.location=CB-nv*sp-dv*sp*.35;PA.rotation_euler=(0,0,.03*sp);PB.rotation_euler=(0,0,-.03*sp);key(PA,g,'location','rotation_euler');key(PB,g,'location','rotation_euler')
        s=back((b-16.05)/.42,1.6) if b>16.05 else 0.;SUN.scale=(max(s,.001),max(s,.001),1);key(SUN,g,'scale')
        for i,o in enumerate(CH):
            u=(b-(16.5,16.64,16.78,16.92)[i])/.2;v=eo(u) if u>0 else 0.;o.scale=(1.35-.35*v,1.35-.35*v,1) if u>0 else (.001,.001,1);o.location.z=.04+.6*(1-v);key(o,g,'scale','location')
        for r,(a,y) in enumerate(ROWS):
            u=(b-(16.94+.07*r))/.34;a.location.y=-(3.6+r*.2)*(1-back(u,1.3)) if u>0 else -(3.6+r*.2);key(a,g,'location')
        u=(b-17.5)/.16;v=eo(u) if u>0 else 0.;hk.scale=(1.5-.5*v,1.5-.5*v,1) if u>0 else (.001,.001,1);hk.location.z=.035+.5*(1-v);hk.rotation_euler=(0,0,radians(-4));key(hk,g,'scale','location')
        d_=.2*sm((b-16.1)/1.5);e_=Vector((d_,-.3,20.6-.9*cl((b-16.1)/1.5)));t_=Vector((d_,-.299,0));v=cl((b-17.58)/.42)**2.4;look(cam,lerp(e_,(.95,.62,1.25),v),lerp(t_,(.95,.621,0),v));key(cam,g)
    print('BUILT japan',flush=True);return render(S,G0,G1,lambda g:pipset(ptx,'fra',g),'jpn')
def china(G0=248,G1=276):
    S=reset();setup(S);gworld((.03,.02,.02),1.,(1.,.82,.6),.55);setm(plane(80),M('lacquer',(.25,.008,.006),.36,coat=.3,bump=(3,.05)))
    GD=M('gold',(.93,.60,.17),.34,metal=1,bump=(90,.12));JADE=M('jade',(.05,.30,.16),.2,coat=1)
    d=Vector((.50,-.42,-.76)).normalized();GZ=9.;sn=sun(d,5.6,1.3,(1.,.84,.60));area((-6,-6,8),(0,0,0),260,12,(1.,.8,.7))
    C=[]
    for i,ch in enumerate('\u98ce\u683c'):
        o=glyph(ch,'MaShanZheng-Regular.ttf',2.75,.16,.018);o.location=(-2.0+i*3.05,.02,0);setm(o,GD);C.append(o)
    u_=.105;cell=[((0,0),(0,5)),((0,5),(5,5)),((5,5),(5,1)),((5,1),(2,1)),((2,1),(2,3)),((2,3),(3.4,3)),((-2,0),(0,0))];SG=[]
    for sy,y0 in((1,2.62),(-1,-2.62)):
        for k in range(-9,10):
            for (a0,a1),(b0,b1) in cell:SG.append(((k*7*u_+a0*u_-2.5*u_,y0+sy*a1*u_-sy*2.5*u_),(k*7*u_+b0*u_-2.5*u_,y0+sy*b1*u_-sy*2.5*u_)))
        SG.append(((-9,y0-sy*4.6*u_),(9,y0-sy*4.6*u_)));SG.append(((-9,y0+sy*4.4*u_),(9,y0+sy*4.4*u_)))
    setm(bars(SG,.034,.03),GD)
    c_=2.3;LS=[]
    for i in range(-9,10):
        LS+=[((i*c_,-15),(i*c_,15)),((-15,i*c_),(15,i*c_))]
        for j in range(-9,10):
            x,y,h=i*c_+c_/2,j*c_+c_/2,c_*.24;LS+=[((x-h,y-h),(x+h,y-h)),((x+h,y-h),(x+h,y+h)),((x+h,y+h),(x-h,y+h)),((x-h,y+h),(x-h,y-h)),((x-c_/2,y),(x-h,y)),((x+h,y),(x+c_/2,y)),((x,y-c_/2),(x,y-h)),((x,y+h),(x,y+c_/2))]
    lat=bars(LS,.17,.02);lat.visible_camera=False;lat.visible_glossy=False;lat.rotation_euler=(0,0,radians(8));sh=Vector((d.x,d.y,0))*(GZ/d.z)
    B=sphere(.24);setm(B,JADE);cam=camera(70)
    for g in range(G0-6,G1+6):
        b=g/SPB
        for o,t in zip(C,(18,18.75)):
            u=(b-(t-.14))/.2;v=eo(u) if u>0 else 0.;sc=1.3-.3*v+.05*hop((b-t-.06)/.25);o.scale=(sc,sc,1) if u>0 else (.001,.001,.001);o.location.z=1.4*(1-v);key(o,g,'scale','location')
        lat.location=Vector((.35*(b-18)+.25*sum(eo((b-t)/.3) for t in(18,18.75,19.5)),.1*(b-18),GZ))+sh;key(lat,g,'location')
        B.location=(2.98,-1.08,.24+9.*(1-cl((b-19.2)/.3))**2+.3*hop((b-19.5)/.3)+3.*cl((b-19.75)/.25)**2);key(B,g,'location')
        u=sm((b-18)/2);v=eo((b-18.0)/.75);camblend(cam,(.7,-.9,1.25),QDOWN,orbit((.1,0,0),15.4-.8*u,-12+10*u,63+4*u),(.1,0,0),v);key(cam,g)
    print('BUILT china',flush=True);return render(S,G0,G1,None,'chn',mpost=8)
for f,(a,b),t in((japan,(221,248),'jpn'),(china,(248,276),'chn')):
    if want(a,b,t) and f() is False:break
