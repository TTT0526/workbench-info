# KEYS (beats 32-40): the last picture is sliced into fourteen strips - and they are piano keys; every key that goes down is a note you hear. The picture fades to ivory, the black keys rise, the ball plays the top line.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
from score import PIANO
G0,G1=450,563;S=reset();setup(S);gworld((.9,.95,1.),.10,(1.,.97,.92),.9);KWd=.72;NW=14;W=NW*KWd;Hh=W*.75
IV=M('ivory',(.80,.78,.71),.32,coat=.3);EB=M('ebony',(.010,.010,.012),.22,coat=.5);PN=M('piano',(.006,.006,.008),.06,coat=1.);GD=M('gold',(.90,.66,.24),.22,metal=1)
def fademat(col):
    m,tx=pipmat(emit=.8,rough=.32);T=m.node_tree;P=T.nodes['Principled BSDF'];mx=T.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[7].default_value=(*col,1);T.links.new(tx.outputs['Color'],mx.inputs[6]);T.links.new(mx.outputs[2],P.inputs['Base Color']);T.links.new(mx.outputs[2],P.inputs['Emission Color']);return m,tx,mx
pm,ptx,pmx=fademat((.80,.78,.71));WK=[];BK={}
for i in range(NW):
    k=box(KWd-.035,Hh+2.,.62,(0,0,0),.015);k.data.transform(Matrix.Translation((0,-1.,-.31)));k.location=((i-NW/2+.5)*KWd,0,0);setm(k,IV);t=piece(((i/NW,0),((i+1)/NW,0),((i+1)/NW,1),(i/NW,1)),W,Hh,(0,0),0);t.parent=k;t.location=(0,0,.002);setm(t,pm);WK.append(k)
for i in range(NW-1):
    if i%7 in(2,6):continue
    k=box(KWd*.56,Hh*.60,.50,(0,0,0),.02);k.data.transform(Matrix.Translation((0,0,.25)));k.location=((i-NW/2+1)*KWd,Hh/2-Hh*.30,-1.3);setm(k,EB);BK[i]=k
setm(box(W+3,.5,3.2,(0,Hh/2+.27,1.25)),PN);setm(box(1.4,Hh+2.6,1.0,(-W/2-.72,-.8,.05),.04),PN);setm(box(1.4,Hh+2.6,1.0,(W/2+.72,-.8,.05),.04),PN);setm(box(W+3,.4,.5,(0,-Hh/2-2.15,-.4),.03),PN);setm(box(W+.1,.05,.07,(0,Hh/2+.0,.02)),M('felt',(.45,.02,.02),.95))
tt=text('KEYS',ff('Playfair'),.95,.05,.008,1.25);place(tt,(.5,.5,.5),(0,Hh/2+.0,1.55));tt.rotation_euler=(pi/2,0,0);setm(tt,GD)
WP={0:0,2:1,4:2,5:3,7:4,9:5,11:6};BP={1:0,3:1,6:3,8:4,10:5}
def keyof(p):
    while p<60:p+=12
    while p>83:p-=12
    o,pc=(p-60)//12,p%12;return ('w',o*7+WP[pc]) if pc in WP else ('b',o*7+BP[pc])
NT={}
for bt,d,p,v in PIANO:
    if bt<60:NT.setdefault(keyof(p),[]).append((bt,d))
def press(b,L):
    v=0.
    for t,d in L:
        if t<=b<t+d+.3:v=max(v,cl((b-t)/.05) if b<t+d+.12 else 1-cl((b-t-d-.12)/.18))
    return v
TOP={}
for bt,d,p,v in PIANO:
    if 33<=bt<60:TOP[bt]=max(TOP.get(bt,0),p)
TL=sorted(TOP.items());B=redball(.3)
def kx(p):
    k,i=keyof(p);return (i-NW/2+.5)*KWd if k=='w' else (i-NW/2+1)*KWd
cam=camera(60);E0=Vector((0,0,W*60/36))
def pre(g):
    b=g/SPB;f=sm((b-32.9)/.9);pmx.inputs[0].default_value=f;pipemit(pm,.8*(1-f));pipset(ptx,'gong',g)
for g in range(G0-6,G1+24):
    b=g/SPB;rise=back((b-33.0)/.5,1.3) if b>33 else 0.
    for i,k in enumerate(WK):
        L=NT.get(('w',i),[])+(NT.get(('b',i),[]) if b<33 else []);k.location.z=-.24*press(b,L)-.9*cl((31.98-b)/.1);key(k,g,'location')
    for i,k in BK.items():k.location.z=-1.3+1.3*rise-.2*press(b,NT.get(('b',i),[]));key(k,g,'location')
    if b<33:B.location=(0,-Hh/2-3,3)
    else:
        i=max([k for k,(t,p) in enumerate(TL) if b>=t],default=-1);t0,p0=TL[i] if i>=0 else (33.,72);t1,p1=TL[i+1] if i+1<len(TL) else (t0+1.5,p0);u=cl((b-t0)/max(t1-t0,1e-6));x=kx(p0)+(kx(p1)-kx(p0))*u
        B.location=(x,-Hh*.18,.3+.05+(1.1*(t1-t0)**.8)*hop(u)+(6*(1-eo((b-33)/.5)) if i<0 else 0));
    key(B,g,'location')
    u=cl((b-32)/8);v=sm((b-32.6)/2.2);camblend(cam,E0,QDOWN,orbit((.2,.6,.2),13.2-1.4*u,-34+26*sm(u),27+4*u),(.2,.6,.2),v);key(cam,g)
area((-6,4,9),(0,0,0),2600,6,(1.,.94,.86));area((7,-7,6),(0,0,0),900,8,(.85,.9,1.));area((0,-2,12),(0,0,0),700,14)
print('BUILT s07',round(time.time()-T0,1),flush=True);render(S,G0,G1,pre,tag='keys',mpost=20)
