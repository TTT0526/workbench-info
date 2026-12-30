# LIGHT / FRANCE (beats 28-32): the last picture melts and runs down like wax. A rose window in a dark stone wall: its panes of coloured glass come alight with the hand drum, the word stands in front, back-lit.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
from score import DJ
G0,G1=394,450;S=reset();setup(S);world((.5,.6,1.),.010);random.seed(6)
setm(plane(140),M('floor',(.02,.02,.024),.22,coat=.6));wall=plane(140,(0,5,0));wall.rotation_euler=(pi/2,0,0);setm(wall,M('stone',(.045,.043,.04),.9,bump=(60,.4)))
WE=empty((0,4.9,4.45));WE.rotation_euler=(pi/2,0,0);WE.scale=(.85,.85,.85);ST=M('tracery',(.012,.012,.013),.7);d=disc(3.55,(0,0,0),96,.06);setm(d,ST);d.parent=WE;tr_=torus(3.55,.13,(0,0,.05),96);setm(tr_,M('rim',(.10,.095,.09),.6));tr_.parent=WE
COL=[(1.,.03,.02),(.02,.10,1.),(1.,.42,.02),(.02,.7,.15),(.45,.04,1.)];PN=[]
def pane(poly,c,grp):
    m=M('glass',tuple(x*.06 for x in c),.3,emit=(c,0.));o=flat([poly],.07);setm(o,m);o.parent=WE;PN.append((m,grp,c))
pane(circ(0,0,.46,28),COL[2],0)
for i in range(6):a=2*pi*i/6;pane(circ(1.12*cos(a),1.12*sin(a),.34,22,1.6,a),COL[i%2],1+i//2)
for i in range(12):a=2*pi*(i+.5)/12;pane(circ(2.55*cos(a),2.55*sin(a),.46,24,1.75,a),COL[(i%3)+2 if i%2 else i%2],4+i//2)
for i in range(12):a=2*pi*i/12;pane(circ(1.85*cos(a),1.85*sin(a),.13,12),COL[3],10)
IV=M('ivory',(.82,.79,.71),.6);LT=[]
for o in glyphs('LUMI\u00c8RE',ff('Playfair'),1.1,.3,.012,1.12,(0,0,0),anchor=(.5,0,0)):
    p=Vector(o.location);o.rotation_euler=(pi/2,0,0);o.location=(p.x,.6,p.y);setm(o,IV);LT.append((o,Vector((p.x,.6,p.y))))
B=redball(.3);HT=[t for t,k in DJ];gl=area((0,4.2,4.6),(0,-6,1),0,6.5,(1.,.6,.7));fill=area((0,-10,5),(0,0,1.5),0,9,(.7,.8,1.))
cam=camera(50);E0=Vector((0,-16,3.3));Q0=qlook(E0,(0,0,3.3));RG,W=rig(E0,Q0,50,5.);Hh=W*.75;pm,ptx=pipmat(emit=.8,rough=.6,back=(.03,.02,.02));SHT,BASE=grid(W,Hh,64,48);SHT.parent=RG;setm(SHT,pm)
xn=BASE[:,0]/W+.5;yn=BASE[:,1]/Hh+.5;SP=.75+.5*np.sin(xn*23.)*np.sin(xn*7.3+1.)+.35*np.sin(xn*61.+2.)
def pre(g):
    b=g/SPB;t=max(b-28.0,0);co=BASE.copy();d_=np.maximum(t*2.3*SP-.25*yn,0)**2;co[:,1]-=d_*Hh*(1.5-.6*yn);co[:,0]+=.05*np.sin(yn*9+xn*30)*np.minimum(d_,1.);setco(SHT,co);pipset(ptx,'india',g)
for g in range(G0-6,G1+24):
    b=g/SPB;n=sum(1 for t in HT if b>=t);pk=sum(math.exp(-(b-t)*6) for t in HT if b>=t)
    for m,grp,c in PN:t=HT[min(grp,len(HT)-1)];on=sm((b-t)/.1) if b>=t else 0.;ekey(m,g,(.75+.35*pk)*on*(1-sm((b-32.0-.03*grp)/.25)))
    off=1-sm((b-32.0)/.4);lkey(gl,g,(60*n+200*pk)*off);lkey(fill,g,260*off)
    for i,(o,p) in enumerate(LT):u=(b-(28.6+.1*i))/.3;o.location=p+Vector((0,0,-2.2*(1-back(u,1.3)) if u>0 else -9));key(o,g,'location')
    T=[27.5]+HT+[32.6];i=max(k for k,t in enumerate(T) if b>=t) if b>=T[0] else 0;t0,t1=T[i],T[min(i+1,len(T)-1)];u=(b-t0)/max(t1-t0,1e-6);X=[-3.6+7.2*((j*5)%12)/11 for j in range(14)];B.location=(X[i]+(X[i+1]-X[i])*u,-1.2,.3+(4. if i==0 else .9+1.7*(t1-t0))*hop(u));key(B,g,'location')
    w=cl((b-28)/4);v=sm((b-28.05)/1.0);camblend(cam,E0,Q0,E0+Vector((1.5*w,1.0*w,-1.0*w)),(0,0,3.3),v);key(cam,g)
print('BUILT s06',round(time.time()-T0,1),flush=True);render(S,G0,G1,pre,tag='france',mpost=20)
