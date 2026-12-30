# DARK (beats 32-36): the window goes out pane by pane and the music stops. In the dark a spark runs along a fuse; the word is only there while the spark passes it.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
G0,G1=450,506;S=reset();setup(S);world((.5,.6,1.),.004);random.seed(7)
setm(plane(140),M('floor',(.05,.05,.055),.55,bump=(200,.15)));IV=M('grey',(.30,.29,.27),.7);LT=text('DARK',ff('Anton'),2.6,.25,.02,1.06);place(LT,(.5,.5,0),(0,.9,0));setm(LT,IV)
PTS=[Vector((-9+18*k/120,-2.2+1.1*math.sin(k/120*pi*3.2)+.5*math.sin(k/120*pi*9),.05)) for k in range(121)]
for k in range(120):setm(rod(PTS[k],PTS[k+1],.035,6),M('fuse%d'%(k%2),(.10,.07,.04),.8))
sm_=M('spark',(1,1,1),.3,emit=((1.,.7,.3),40.));sk=sphere(.07);setm(sk,sm_);sk.visible_shadow=False;pl=point((0,0,0),0,(1.,.62,.28),.05);SPK=[]
for i in range(14):o=sphere(.022);setm(o,sm_);o.visible_shadow=False;SPK.append(o)
B=redball(.3);cam=camera(50);E0=Vector((0,-15,3.5));Q0=qlook(E0,(0,0,3.5));RG,W=rig(E0,Q0,50,5.);Hh=W*.75;pm,ptx=pipmat(emit=.8,rough=.6,back=(0,0,0));SHT=piece(((0,0),(1,0),(1,1),(0,1)),W,Hh,(0,0),0);SHT.parent=RG;setm(SHT,pm)
rs=random.Random(3)
def path(s):
    s=min(max(s,0),1)*120;k=min(int(s),119);return PTS[k].lerp(PTS[k+1],s-k)
MT=[motes(90,((-9,9),(-5,2),(.1,2.5)),1),motes(90,((-9,9),(-5,2),(.1,2.5)),2)]
for g in range(G0-6,G1+10):
    b=g/SPB;drift(MT,g,b-32);SHT.scale=(1,1,1) if b<32.62 else (.001,.001,.001);key(SHT,g,'scale');s=cl((b-32.7)/3.25)**1.5;p=path(s);on=1. if 32.7<=b<35.95 else 0.
    sk.location=p+Vector((0,0,.06));sk.scale=(on+.001,)*3;key(sk,g,'location','scale');pl.location=p+Vector((0,0,.5));key(pl,g,'location');lkey(pl,g,(90+30*rs.random())*on*(1+.8*cl((b-34)/2)))
    for o in SPK:o.location=p+Vector((rs.uniform(-.5,.5),rs.uniform(-.5,.5),rs.uniform(0,.7)));o.scale=(on*rs.random()+.001,)*3;key(o,g,'location','scale')
    q=path(s+.07);B.location=(q.x,q.y+.05,.3+.25*abs(sin(b*pi*2)));key(B,g,'location')
    w=cl((b-32.6)/3.4);camblend(cam,E0,Q0,orbit((p.x*.5,-.4,.2),13.5-1.5*w,-10+20*w,52-6*w),(p.x*.5,-.4,.2),sm((b-32.62)/.02));key(cam,g)
print('BUILT s07',round(time.time()-T0,1),flush=True);render(S,G0,G1,lambda g:pipset(ptx,'france',g),tag='dark',mpost=8)
