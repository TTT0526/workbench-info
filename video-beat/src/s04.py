# COLOR / INDIA (beats 20-24): the last picture rolls up like a scroll; rani-pink ground, a dot rangoli that grows one ring per drum stroke around the Hindi word for colour, a red ball skipping round the rings.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
from score import TABLA
G0,G1=281,338;S=reset();setup(S);world((1.,.93,.9),.07);random.seed(2)
setm(plane(90),M('rani',(.060,.005,.034),.85,bump=(300,.2),sheen=.2));MG=M('genda',(.80,.30,.012),.7);TL=M('teal',(.012,.30,.30),.7);WH=M('chalk',(.86,.84,.78),.9)
RN=[];RD=[]
for k in range(6):
    r=2.9+.62*k;n=16+6*k;e=join([disc(.19-.008*k,(r*cos(2*pi*i/n),r*sin(2*pi*i/n),.003),20,.05) for i in range(n)]);only(e);bpy.ops.object.transform_apply(location=True);setm(e,(WH,MG,TL)[k%3]);RN.append(e);RD.append(r)
W1=cglyph('\u0930\u0902\u0917','RozhaOne-Regular.ttf',2.5,.12,.012);W1.location=(0,-.1,.02);setm(W1,WH)
PT=[]
for i in range(8):
    a=2*pi*i/8;o=prism([(0,0),(.34,.2),(.8,0),(.34,-.2)],.04);o.rotation_euler=(0,0,a);o.location=(6.75*cos(a),6.75*sin(a),0);setm(o,MG);PT.append(o)
B=redball(.3);ST=[t for t,nm in TABLA]
cam=camera(70);HC=12*70/36;E0=Vector((0,0,HC));RG,W=rig(E0,QDOWN,70,HC-4.);Hh=W*.75;pm,ptx=pipmat(emit=.8,rough=.6,back=(.03,.02,.02));SHT,BASE=grid(W,Hh,2,90);SHT.parent=RG;setm(SHT,pm);R0=.42
def pre(g):
    b=g/SPB;yr=-Hh/2+Hh*1.03*cl((b-20.02)/.62);co=BASE.copy();s_=yr-co[:,1];m=s_>0;an=s_[m]/R0;r_=np.maximum(R0-.011*an,.12);co[m,1]=yr-r_*np.sin(an);co[m,2]=R0-r_*np.cos(an);co[:,1]+=Hh*1.3*cl((b-20.62)/.3)**2;setco(SHT,co);pipset(ptx,'china',g)
for g in range(G0-6,G1+24):
    b=g/SPB
    for k,e in enumerate(RN):
        t=ST[min(2*k,len(ST)-1)];u=(b-t)/.3;s=back(u,1.6) if u>0 else .001;e.scale=(s,s,1);e.rotation_euler=(0,0,(1-eo(u))*(1.2 if k%2 else -1.2)+.06*b*(1 if k%2 else -1));key(e,g,'scale','rotation_euler')
    stamp(W1,g,b,21,.02,.16,1.6)
    for i,o in enumerate(PT):u=(b-23-.03*i)/.25;s=back(u,1.6) if u>0 else .001;o.scale=(s,s,1);key(o,g,'scale')
    T=[19.5]+ST+[24.6];i=max(k for k,t in enumerate(T) if b>=t) if b>=T[0] else 0;t0,t1=T[i],T[min(i+1,len(T)-1)];u=(b-t0)/max(t1-t0,1e-6);rp=lambda j:Vector((RD[min(j//2,5)]*cos(-.9+j*.55),RD[min(j//2,5)]*sin(-.9+j*.55),0))
    p=rp(max(i-1,0)).lerp(rp(i),sm(u)) if i>0 else rp(0);B.location=(p.x,p.y,.35+(4. if i==0 else 1.9*(t1-t0)**1.2)*hop(u));key(B,g,'location')
    u=cl((b-20)/4);v=sm((b-20.1)/1.5);camblend(cam,E0,QDOWN,orbit((0,-.1,.2),22.5-1.5*u,-8+16*u,74-10*u),(0,-.1,.2),v);key(cam,g)
area((-8,-6,9),(0,0,0),4200,5,(1.,.93,.82));area((7,6,7),(0,0,0),700,10,(.85,.9,1.))
print('BUILT s04',round(time.time()-T0,1),flush=True);render(S,G0,G1,pre,tag='india',mpost=20)
