# TAIKO (beats 12-16): the last picture is smashed like a pane; behind it a flat indigo-and-white crest (mitsudomoe) that turns a third on every DON, struck by two real sticks.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
from score import DON
G0,G1=169,225;S=reset();setup(S);world((.85,.9,1.),.16);random.seed(7)
setm(plane(80),M('ai',(.014,.028,.095),.95,bump=(300,.25),spec=.1,sheen=.3))
a=1.25;h=a*3**.5/2;SG=set();P=lambda i,j:(round(i*a+j*a/2,4),round(j*h,4))
for j in range(-7,8):
    for i in range(-14,15):
        for tri in((P(i,j),P(i+1,j),P(i,j+1)),(P(i+1,j),P(i+1,j+1),P(i,j+1))):
            c=(round(sum(p[0] for p in tri)/3,4),round(sum(p[1] for p in tri)/3,4))
            for k in range(3):SG.add(tuple(sorted((tri[k],tri[(k+1)%3]))));SG.add((tri[k],c))
setm(bars([s for s in SG if abs(s[0][0])<9.5 and abs(s[0][1])<7],.022,.003,.002),M('ai2',(.05,.09,.25),.9))
WH=M('gofun',(.86,.83,.74),.9,bump=(120,.2),spec=.1);RED=M('shu',(.58,.045,.025),.85,spec=.15);Rc=2.5;C=Vector((-1.45,0,0));cr=empty(C);rh=Rc*.30;n=40
for k in range(3):
    th=radians(90+120*k);n=60;PH=205;pt=lambda r,ph:(r*cos(th+radians(ph)),r*sin(th+radians(ph)))
    ro=lambda ph:Rc*(.84+.16*sm(ph/60));ri=lambda ph:Rc*(.44+.46*sm(ph/70)) if ph<70 else Rc*(.90+.10*((ph-70)/(PH-70))**1.3)
    t=band([pt(ro(PH*i/n),PH*i/n) for i in range(n+1)],[pt(ri(PH*i/n),PH*i/n) for i in range(n+1)],.004,.03);setm(t,WH);t.parent=cr
    d=disc(Rc*.40,(Rc*.44*cos(th),Rc*.44*sin(th),.0035),64,.03);setm(d,WH);d.parent=cr
tr=torus(Rc*1.17,.07,(0,0,.012),128);tr.scale=(1,1,.25);setm(tr,WH);tr.parent=cr
tai=cglyph('\u592a','YujiSyuku-Regular.ttf',2.0,.03);tai.location=(3.4,1.2,.02);ko=cglyph('\u9f13','YujiSyuku-Regular.ttf',2.0,.03);ko.location=(3.4,-1.1,.02);setm(tai,WH);setm(ko,WH)
hk=prism(rr(.6,.6,.06,6),.03,(2.25,-2.2,.02));setm(hk,RED);hc=cglyph('\u97f3','YujiSyuku-Regular.ttf',.40,.012);setm(hc,WH);hc.parent=hk;hc.location=(0,0,.031)
HIN=woodm((.50,.36,.20),(.78,.62,.40),(6,1,1),.55);TH=radians(18);REST=radians(-34)
def stick(tg,ang):
    d=Vector((cos(ang),sin(ang),0));pv=empty(Vector((tg[0],tg[1],1.36))-d*4.18);pv.rotation_euler=(0,0,ang);el=empty((0,0,0),pv);s=cyl(.125,4.4,(2.2,0,0),24,.085);s.rotation_euler=(0,pi/2,0);setm(s,HIN);s.parent=el;return el
SR_=stick(C+Vector((.55,-.65,0)),radians(21));SL=stick(C+Vector((.45,.75,0)),radians(-21))
HR=[12,14,15,15.5];HL=[13,14.5,15.25,15.5]
def swing(b,H):
    th=REST
    for t in H:
        if t-.3<=b<=t:th=max(th,REST+(TH-REST)*((b-(t-.3))/.3)**2.2)
        elif t<b<t+.3:th=max(th,TH+(REST-TH)*eo((b-t)/.3))
    return th
cam=camera(70);HC=10*70/36;E0=Vector((0,0,HC));RG,W=rig(E0,QDOWN,70,HC-3.4);Hh=W*.75;pm,ptx=pipmat(emit=.8,rough=.6,back=(.75,.73,.68))
IU,IV=.44,.5;AN=sorted(random.uniform(0,2*pi) for _ in range(11));RR=[0,.07,.17,.33,.6,1.5];SH=[]
for i in range(len(RR)-1):
    for j in range(len(AN)):
        a0,a1=AN[j],AN[(j+1)%len(AN)]+(2*pi if j==len(AN)-1 else 0);pt=lambda r,a_:(IU+r*cos(a_),IV+r*sin(a_)/.75)
        r0=RR[i]*(1+.2*math.sin(j*7.1+i));r1=RR[i+1]*(1+.2*math.sin(j*3.3+i*2));am=(a0+a1)/2
        poly=clipsq(([pt(r0,a0)] if r0<1e-6 else [pt(r0,a0),pt(r0,a1)][::-1])+[pt(r1,a0),pt(r1,am),pt(r1,a1)]) if True else []
        if len(poly)<3:continue
        o=piece(poly,W,Hh,(0,0),0);o.parent=RG;setm(o,pm);q=Vector(o.location);dr=Vector((cos(am),sin(am)*1.,0));SH.append((o,q,dr,i,Vector((random.uniform(-1,1),random.uniform(-1,1),random.uniform(-1,1))).normalized(),random.uniform(.7,1.3)))
for g in range(G0-6,G1+24):
    b=g/SPB
    for o,q,dr,i,ax,rn in SH:
        u=(b-12.0-.035*i)/.95;u=max(u,0);o.location=q+dr*W*1.5*rn*u**1.5+Vector((0,0,2.2*rn*u));o.rotation_mode='AXIS_ANGLE';o.rotation_axis_angle=(4.5*rn*u,ax.x,ax.y,ax.z);key(o,g,'location','rotation_axis_angle')
    cr.rotation_euler=(0,0,-sum(radians(120)*back((b-t)/.32,1.5) for t,_ in DON if b>t));s=1+.07*sum(math.exp(-(b-t)*7) for t,_ in DON if b>=t);cr.scale=(s,s,1);key(cr,g,'rotation_euler','scale')
    SR_.rotation_euler=(0,swing(b,HR),0);SL.rotation_euler=(0,swing(b,HL),0);key(SR_,g,'rotation_euler');key(SL,g,'rotation_euler')
    stamp(tai,g,b,13,.02);stamp(ko,g,b,14,.02);stamp(hk,g,b,14.5,.02,big=1.5)
    u=cl((b-12)/4);v=sm((b-12.05)/1.3);pk=sum(math.exp(-(b-t)*6) for t,_ in DON if b>=t);camblend(cam,E0,QDOWN,orbit((-.1,0,0),19.-.9*u-.3*pk,7*u,80-9*u),(-.1,0,0),v,radians(-3*u));key(cam,g)
area((-7,6,7),(0,0,0),3000,4,(1.,.93,.84));area((5,-6,9),(0,0,0),350,12,(.8,.88,1.))
print('BUILT s02',round(time.time()-T0,1),flush=True);render(S,G0,G1,lambda g:pipset(ptx,'drum',g),tag='taiko',mpost=20)
