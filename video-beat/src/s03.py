# COLOR / CHINA (beats 16-20): the last picture folds shut like a six-panel screen; imperial-yellow silk, a vermilion frame that draws one length per drum stroke, and the two characters for colour stamped on the cymbal hits.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
from score import TOM,CYM
G0,G1=225,281;S=reset();setup(S);gworld((1.,.95,.85),.16,(1.,.86,.62),.45);random.seed(3)
setm(plane(80),M('silk',(.66,.33,.012),.55,bump=(420,.2),sheen=.15));RED=M('zhu',(.40,.012,.010),.55,bump=(150,.12));GD=M('jin',(.90,.66,.24),.3,metal=1,bump=(30,.05))
w,h=9.3,6.8;CN=[(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)];SEG=[]
for k in range(4):
    A_,B_=Vector(CN[k]),Vector(CN[(k+1)%4]);n=3 if k%2==0 else 2
    for j in range(n):
        p=A_.lerp(B_,j/n);L=(B_-A_).length/n;o=bars([((0,0),(L,0)),((.15,.15),(L-.15 if j==n-1 else L+.15,.15))],.05,.008,.003);o.location=(p.x,p.y,0);o.rotation_euler=(0,0,math.atan2((B_-A_).y,(B_-A_).x));setm(o,RED);SEG.append(o)
F='MaShanZheng-Regular.ttf';Q=[]
for ch,x in(('\u989c',-2.1),('\u8272',2.15)):o=cglyph(ch,F,3.7,.06,.008);o.location=(x,.1,.02);setm(o,RED);Q.append(o)
sl=prism(rr(.8,.8,.08,6),.04,(4.0,-2.75,.02));setm(sl,GD);B=redball(.3)
cam=camera(70);HC=10*70/36;E0=Vector((0,0,HC));RG,W=rig(E0,QDOWN,70,HC-3.4);Hh=W*.75;pm,ptx=pipmat(emit=.8,rough=.5,back=(.55,.38,.10));NP=6;PN=[]
for i in range(NP):o=piece(((i/NP,0),((i+1)/NP,0),((i+1)/NP,1),(i/NP,1)),W,Hh,(0,0),0);o.parent=RG;setm(o,pm);PN.append(o)
TT=[t for t,_,_ in TOM]
for g in range(G0-6,G1+24):
    b=g/SPB;th=radians(87)*sm((b-16.02)/.5);sx=-W*1.5*cl((b-16.45)/.4)**2;p=W/NP
    for i,o in enumerate(PN):o.location=(-W/2+(i+.5)*p*cos(th)+sx,0,p/2*sin(th));o.rotation_euler=(0,th if i%2 else -th,0);key(o,g,'location','rotation_euler')
    for t,o in zip(TT,SEG):u=(b-t)/.22;s=eo(u) if u>0 else .0005;o.scale=(s,1 if u>0 else .0005,1);key(o,g,'scale')
    for t,o in zip(CYM,Q):stamp(o,g,b,t,.02,.14,1.7)
    stamp(sl,g,b,19.5,.02,.14,1.6)
    T=[15.6]+TT+[20.6];i=max(k for k,t in enumerate(T) if b>=t) if b>=T[0] else 0;t0,t1=T[i],T[min(i+1,len(T)-1)];u=(b-t0)/max(t1-t0,1e-6);B.location=(0.05,-2.75,.34+(5. if i==0 else 2.*(t1-t0)**1.1)*hop(u));key(B,g,'location')
    u=cl((b-16)/4);v=sm((b-16.03)/1.1);pk=sum(math.exp(-(b-t)*5) for t in CYM if b>=t);jx=.12*pk*sin(b*40);jy=.12*pk*cos(b*33)
    camblend(cam,E0,QDOWN,orbit((jx,jy,0),19.2-.8*u-1.1*pk,-6+10*u,83-6*u),(jx,jy,0),v,radians(4-8*u));key(cam,g)
area((7,6,7),(0,0,0),1500,4.5,(1.,.92,.80));area((-5,-6,9),(0,0,0),150,12,(.85,.9,1.))
print('BUILT s03',round(time.time()-T0,1),flush=True);render(S,G0,G1,lambda g:pipset(ptx,'impact' if False else 'japan',g),tag='china',mpost=20)
