from room import *
V=lambda *a:np.array(a,float)
nm=lambda v:v/(np.linalg.norm(v)+1e-9)
def sm(t,a,b):
    x=min(1,max(0,(t-a)/(b-a)));return x*x*(3-2*x)
def key(t,ks):
    if t<=ks[0][0]:return np.array(ks[0][1],float)
    for(a,p),(b,q) in zip(ks,ks[1:]):
        if t<=b:return np.array(p,float)+(np.array(q,float)-np.array(p,float))*sm(t,a,b)
    return np.array(ks[-1][1],float)
def hairmat(n,c,r=.45):
    m=bpy.data.materials.new(n);nt=m.node_tree;nt.nodes.clear();o=nt.nodes.new('ShaderNodeOutputMaterial');h=nt.nodes.new('ShaderNodeBsdfHairPrincipled');h.parametrization='COLOR';h.inputs['Color'].default_value=c;h.inputs['Roughness'].default_value=r;h.inputs['Radial Roughness'].default_value=.5;nt.links.new(h.outputs[0],o.inputs[0]);return m
def ball(n,c,r,m,sc=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=20,radius=r,location=c);o=bpy.context.object;o.name=n;o.scale=sc;o.data.materials.append(m);[setattr(p,'use_smooth',True) for p in o.data.polygons];return o
skin=mat('skin',lin('E0A283'),.5,Subsurface_Weight=.25,Subsurface_Scale=.02);lash=mat('lash',lin('2A1812'),.6);lip=mat('lip',lin('A85648'),.5)
furM=hairmat('furM',lin('5B4A8C'));skM=mat('skM',lin('2A2140'),.8);claw=mat('claw',lin('E9DFC4'),.3)
skC=mat('skC',lin('1E4A50'),.38,Sheen_Weight=.4);bump(skC,55,.25)
# blanket
cz=np.load('cloth.npz');CA,CB=cz['A'],cz['B'];nx,ny=int(cz['nx']),int(cz['ny'])
bk=mat('blanket',lin('B5523B'),.9,Sheen_Weight=.5);bump(bk,160,.3)
bl=mesh('blanket',CA,[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)],bk);so=bl.modifiers.new('s','SOLIDIFY');so.thickness=.022;so.offset=1;su=bl.modifiers.new('ss','SUBSURF');su.levels=su.render_levels=1
uvi=np.arange(nx*ny);bx=(uvi%nx)/(nx-1);by=(uvi//nx)/(ny-1)
def blanket(k,t):
    w=np.exp(-((CA[:,0]-.56)/.3)**2);kk=np.clip(k*1.25-.25*np.abs(CA[:,0]-.56)*2,0,1)[:,None];P=CA*(1-kk)+CB*kk
    P[:,2]+=.045*w*math.sin(math.pi*k)*np.exp(-((P[:,1]-.02)/.16)**2)+.006*math.sin(t*1.9)*np.exp(-((P[:,0]+.2)/.4)**2)*np.exp(-((P[:,1]-.5)/.3)**2)
    bl.data.vertices.foreach_set('co',P.astype('f').ravel());bl.data.update()
# foot
FT=Tube('foot',skin,30,24);TO=[Tube('toe%d'%i,skin,12,14) for i in range(5)]
def foot(out,wig,t):
    d=V(0,.26*(1-out),-.05*(1-out))
    for T_ in [FT]+TO:T_.o.hide_render=out<.02
    a=V(.56,-.02,.585)+d
    FT.set([a+V(0,.22,.01),a+V(0,.08,.008),a,a+V(0,-.055,.004),a+V(-.004,-.085,.05),a+V(-.008,-.10,.10),a+V(-.01,-.105,.145)],[.045,.04,.041,.046,.042,.047,.030])
    for i,T in enumerate(TO):
        x=-.048+i*.0225;w=.012*wig*math.sin(t*9+i*.9);b=a+V(x,-.102,.142-.0035*i*i*.45);r=[.0165,.0135,.0125,.0115,.0105][i]
        T.set([b,b+V(0,-.002-w,.016),b+V(0,-.004-w*2,.031-.002*i)],[r*.9,r*1.05,r*.75])
# child head
HC=V(-.73,.40,.755);hd=Tube('head',skin,30,28);u=np.linspace(0,math.pi,9);hd.set([HC+V(.155*math.cos(a),0,0) for a in u],[.15*math.sin(a)+.002 for a in u])
hair=Fur('hair',hairmat('hh',lin('4A2816')),20000,.06,.0011,6,3,.82);i=(hair.u*29).astype(int);j=(hair.a*28).astype(int)%28;p=hd.V[i,j]-HC;face=nm(V(.0,-1,.32));f=(p@face)/.15;keep=(f<.5)&(p[:,0]<.095);keep|=(p[:,0]<-.085)&(f<.8);hair.L*=np.where(keep,1,0);hair.set(hd,.12,.2,1.,-1.)
side=V(1,0,0);upf=nm(np.cross(side,face))  # face axes: 'down the face' = +x
def onface(a,b,r=.152):
    d=nm(face+upf*a+side*b);return HC+d*r
nose=ball('nose',onface(0,.12,.158),.017,skin);ear=ball('ear',HC+V(.01,.02,.148),.032,skin,(1.1,.5,.7))
for q in(-.34,.34):ball('chk',onface(q*1.25,.27,.138),.022,mat('ck',lin('E08A70'),.6,Subsurface_Weight=.3),(1,1,1))
EL=[Tube('lid%d'%k,lash,14,8) for k in(0,1)];EO=[ball('eo%d'%k,onface(q,-.02,.142),.021,mat('eo',(.012,.008,.006),.08)) for k,q in enumerate((-.36,.36))];mth=Tube('mth',lip,16,8)
def kid(open_,smile):
    for k,q in enumerate((-.36,.36)):
        op=open_ if k==1 else open_*.0
        EO[k].scale=(max(.001,op),)*3;EL[k].set([onface(q+w,.0+.10*(1-w*w/.0196)*(1-2*op)*(1 if not(k==0 and smile>.5) else -.8)) for w in np.linspace(-.14,.14,5)],[.0015,.004,.0045,.004,.0015])
    mth.set([onface(w,.36-(.055*smile)*(w/.16)**2+.02) for w in np.linspace(-.16,.16,5)*(.45+.75*smile)],[.002,.0045,.005,.0045,.002])
# furry monster arm / long smooth arm
class Hand:
    def __init__(s,n,m,nf,L,rf,rw,fm=None,cl=None):
        s.L,s.rf,s.nf=L,rf,nf;s.arm=Tube(n+'a',m,46,22);s.palm=Tube(n+'p',m,20,22);s.f=[Tube(n+'f%d'%i,m,18,14) for i in range(nf+1)];s.cl=[Tube(n+'c%d'%i,cl,10,10) for i in range(nf+1)] if cl else [];s.rw=rw
        s.fur=[(Fur(n+'fa',fm,15000,.050,.0011,5,1),s.arm,.28),(Fur(n+'fp',fm,5000,.030,.0010,5,2),s.palm,.2)]+[(Fur(n+'ff%d'%i,fm,1300,.022,.0008,4,5+i,umax=.86),T,.1) for i,T in enumerate(s.f)] if fm else []
    def set(s,path,H,fw,up,curl,spread=.22,thumb=.4,rootr=1.25):
        H=np.array(H,float);fw=nm(np.array(fw,float));up=np.array(up,float);up=nm(up-fw*(up@fw));sd=np.cross(fw,up);w=s.rw;L=s.L
        s.arm.set(list(path)+[H-fw*.05,H+fw*.02],[w*rootr]*len(path)+[w*.95,w*.8])
        s.palm.set([H-fw*.03,H+fw*.02,H+fw*.07,H+fw*.115],[w*.7,w*1.1,w*1.25,w*.75])
        for i,T in enumerate(s.f):
            th=i==s.nf;o=(i-(s.nf-1)/2)/max(1,(s.nf-1)/2)
            b=H+fw*(.095 if not th else .035)+sd*(o*w*.95 if not th else -w*1.05);d=nm(fw+sd*o*spread) if not th else nm(fw*.55-sd*.9-up*.25);l=L*(1-.12*o*o)*(.8 if th else 1);c=(curl[i] if hasattr(curl,'__len__') else curl) if not th else thumb
            P=[b-d*.02,b];a=0
            for q in range(3):a+=c*.62;P.append(P[-1]+(d*math.cos(a)-up*math.sin(a))*l/3)
            T.set(P,[s.rf,s.rf*1.05,s.rf,s.rf*.9,s.rf*.62]);
            if s.cl:e=nm(P[-1]-P[-2]);T2=s.cl[i];T2.set([P[-1]-e*.012,P[-1]+e*.018,P[-1]+e*.042-up*.008],[s.rf*.55,s.rf*.42,.0008])
        for F,T,g in s.fur:F.set(T,g)
        s.tip=P[-1]
    def vis(s,v):
        for o in [s.arm.o,s.palm.o]+[T.o for T in s.f+s.cl]+[F[0].o for F in s.fur]:o.hide_render=not v
M=Hand('M',skM,3,.15,.024,.043,furM,claw);C=Hand('C',skC,3,.21,.015,.030)
def marm(H,fw,up,curl,rx=.5,**k):
    H=np.array(H,float);h=max(0,(H[2]-.25)/.5);ex=V(rx,-.14,.15);mid=(ex+H)/2+V(.03,-.17*h-.02,-.03*h);M.set([V(rx-.04,.35,.13),V(rx-.02,.08,.13),ex,mid],H,fw,up,curl,**k)
def carm(H,fw,up,curl,sag=.0,**k):
    H=np.array(H,float);r=V(2.72,-1.0,1.25);d=H-r;C.set([r,r+d*.25+V(0,-.05,.13-sag),r+d*.52+V(0,-.10,.17-sag),r+d*.78+V(0,-.05,.10-sag*.5)],H,fw,up,curl,**k)
def eyes(n,col,st,r):
    return [Eye(n+str(k),col,st) for k in(0,1)],r
ME,MR=eyes('me',(1,.46,.03),1.5,.082);CE,CR=eyes('ce',(.42,1,.86),1.3,.09)
def seteyes(E,r,c,dirv,gap,sl=0,**k):
    c=np.array(c,float);d=nm(np.array(dirv,float));sd=nm(np.cross(d,V(0,0,1)))
    for q,e in enumerate(E):
        s=-1 if q==0 else 1;e.o.location=c+sd*s*gap*-1*-1;e.o.rotation_euler=Vector(-d).to_track_quat('Y','Z').to_euler();e.o.scale=(r,)*3;e.draw(slant=sl*s,**k)
def eyevis(E,v):
    for e in E:e.o.hide_render=not v
# pyjama shoulder, hugging arm
pj=mat('pj',lin('D9B45A'),.9,Sheen_Weight=.4);bump(pj,140,.25);Tube('neck',skin,12,18).set([HC+V(.10,.03,-.03),HC+V(.20,.06,-.05)],[.065,.07]);Tube('sh',pj,20,24).set([(-.56,.46,.68),(-.52,.47,.68),(-.42,.48,.665),(-.2,.5,.65)],[.075,.105,.125,.13])
slv=Tube('slv',pj,24,20);hnd=Tube('hnd',skin,16,16)
def hug(k):
    for o in(slv.o,hnd.o):o.hide_render=k<=.01
    a=V(-.44,.42,.77);b=V(-.40,.20,.70+.16*k);c=V(-.36,.02,.60+.21*k);slv.set([a,(a+b)/2+V(0,0,.03),b,c],[.06,.055,.047,.042]);d=nm(c-b);hnd.set([c-d*.01,c+d*.03,c+d*.065,c+d*.085],[.026,.034,.032,.012])
# night sky card
n=768;yy,xx=np.mgrid[0:n,0:n]/n;im=np.ones((n,n,4),'f');g=yy[...,None];im[...,:3]=np.array([.05,.14,.36])*(1-g)+np.array([.008,.022,.085])*g
rg=np.random.default_rng(4)
for _ in range(170):
    x,y=rg.random(2);b=rg.random()**3*.9+.12;im[...,:3]+=(b*np.exp(-(((xx-x)**2+(yy-y)**2)*n*n)/(1.1+1.6*b)))[...,None]*np.array([.8,.9,1])
q=np.hypot(xx-.60,yy-.43);mk=np.clip((.045-q)*n/2,0,1);cr_=1-.16*sum(np.exp(-((xx-.60-a)**2+(yy-.43-b)**2)/c**2) for a,b,c in((.012,.012,.011),(-.018,.0,.013),(.006,-.02,.009),(-.006,.024,.007)));im[...,:3]=im[...,:3]*(1-mk[...,None])+mk[...,None]*np.array([1,.96,.82])*1.5*cr_[...,None]+(np.exp(-np.maximum(q-.045,0)/.05)*.22*(1-mk))[...,None]*np.array([.6,.75,1])
si=bpy.data.images.new('sky',n,n,float_buffer=True);si.pixels.foreach_set(im.astype('f').ravel());sk=bpy.data.materials.new('sky');nt=sk.node_tree;nt.nodes.clear();o=nt.nodes.new('ShaderNodeOutputMaterial');e=nt.nodes.new('ShaderNodeEmission');t=nt.nodes.new('ShaderNodeTexImage');t.image=si;nt.links.new(t.outputs[0],e.inputs[0]);nt.links.new(e.outputs[0],o.inputs[0]);e.inputs[1].default_value=.42
sp=mesh('sky',[(-4,5,-1),(5,5,-1),(5,5,8),(-4,5,8)],[(0,1,2,3)],sk);uv=sp.data.uv_layers.new()
for i,c in enumerate(((0,0),(1,0),(1,1),(0,1))):uv.data[i].uv=c
sp.visible_shadow=sp.visible_diffuse=sp.visible_glossy=False
S.view_settings.exposure=1.3
# dark bodies
mb=Tube('mbody',skM,20,24);mb.set([(.1,.62,.02),(.12,.6,.14),(.12,.6,.27)],[.3,.33,.2]);mbf=Fur('mbf',furM,14000,.07,.0014,5,9);mbf.set(mb,.3)
cb=Tube('cbody',skC,24,24)
# plush rabbit (original)
PR=bpy.data.objects.new('plush',None);COL.objects.link(PR);pm=mat('pm',lin('E8D9C0'),.95);pf=hairmat('pf',lin('E9D8BC'),.6);PF=[]
for n,P,R,c in(('b',[(0,0,-.10),(0,0,-.05),(0,0,.02),(0,0,.055)],[.035,.066,.052,.03],5000),('h',[(0,0,.035),(0,0,.06),(0,0,.105),(0,0,.15),(0,0,.163)],[.01,.05,.066,.045,.01],5000),('e1',[(-.03,0,.14),(-.05,.0,.21),(-.085,-.01,.27),(-.12,-.02,.25)],[.016,.022,.022,.010],1800),('e2',[(.03,0,.14),(.045,0,.22),(.05,0,.31),(.05,0,.33)],[.016,.022,.02,.008],1800),('a1',[(-.04,0,.02),(-.085,-.02,-.01),(-.11,-.03,-.05)],[.018,.021,.017],1200),('a2',[(.04,0,.02),(.085,-.02,-.01),(.11,-.03,-.05)],[.018,.021,.017],1200),('l1',[(-.03,-.01,-.09),(-.045,-.04,-.13),(-.05,-.06,-.17)],[.024,.025,.022],1300),('l2',[(.03,-.01,-.09),(.045,-.04,-.13),(.05,-.06,-.17)],[.024,.025,.022],1300)):
    T=Tube('pl'+n,pm,20,18).set(P,R);F=Fur('pf'+n,pf,c,.011,.0007,4,len(n)+c%7,.4);F.set(T,.1);T.o.parent=PR;F.o.parent=PR;PF+=[T.o,F.o]
for x in(-.026,.028):
    o=ball('btn',(x,-.062,.105),.0095,lash,(1,.5,1));o.parent=PR;PF.append(o)
sc=Tube('scarf',mat('scf',lin('C23B2E'),.9),30,12);a=np.linspace(0,2*math.pi,14);sc.set([(.047*math.cos(q),.047*math.sin(q),.045+.004*math.sin(3*q)) for q in a],[.013]*14);sc.o.parent=PR;PF.append(sc.o)
def plush(loc=None,rot=(0,0,0)):
    for o in PF:o.hide_render=loc is None
    if loc is not None:PR.location=loc;PR.rotation_euler=rot
exec(open(HERE+'/shots.py').read())
def go(ts,out,pct=66.667,spp=20):
    S.render.resolution_percentage=round(pct);S.cycles.samples=spp;S.cycles.use_adaptive_sampling=True;S.cycles.adaptive_threshold=.03;S.render.threads_mode='FIXED';S.render.threads=int(os.environ.get('TH','4'))
    for n,t in ts:
        f=f'{out}/{n:04d}.png'
        if os.path.exists(f):continue
        t0=time.time();shot(t);S.render.filepath=f;bpy.ops.render.render(write_still=True);print('F',n,round(t,2),round(time.time()-t0,1),flush=True)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='s':
        o=sys.argv[2];os.makedirs(o,exist_ok=True);go([(int(float(x)*100),float(x)) for x in sys.argv[4:]],o,float(sys.argv[3]),12)
    else:
        a,b,st=map(int,sys.argv[2:5]);os.makedirs('fr',exist_ok=True);go([(i,i/12) for i in range(a,b,st)],'fr',66.667,10)
