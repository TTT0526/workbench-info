# RHYTHM (beats 32-40): the last picture is sliced into fourteen strips - they are the tops of columns, and every column that jumps is a piano note you hear. The picture fades to ivory, the word rides the columns, the ball plays the top line.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
from score import PIANO
G0,G1=450,563;S=reset();setup(S);gworld((.9,.95,1.),.07,(1.,.97,.92),.6);KWd=.72;NW=14;W=NW*KWd;Hh=W*.75;UP=1.0
setm(plane(120,(0,0,-.012)),M('floor',(.03,.032,.04),.3,coat=.4))
PAL=[(.014,.028,.095),(.66,.33,.012),(.36,.012,.10),(.50,.085,.006),(.40,.012,.010),(.012,.30,.30)];INK=M('ink',(.012,.012,.014),.9,spec=.08)
def fademat(col):
    m,tx=pipmat(emit=.8,rough=.32);T=m.node_tree;P=T.nodes['Principled BSDF'];mx=T.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[7].default_value=(*col,1);T.links.new(tx.outputs['Color'],mx.inputs[6]);T.links.new(mx.outputs[2],P.inputs['Base Color']);T.links.new(mx.outputs[2],P.inputs['Emission Color']);return m,tx,mx
pm,ptx,pmx=fademat((.80,.78,.71));WK=[]
for i in range(NW):
    k=box(KWd-.03,Hh,3.,(0,0,0),.012);k.data.transform(Matrix.Translation((0,0,-1.5)));k.location=((i-NW/2+.5)*KWd,0,0);setm(k,M('side%d'%i,PAL[i%6],.55));t=piece(((i/NW,0),((i+1)/NW,0),((i+1)/NW,1),(i/NW,1)),W,Hh,(0,0),0);t.parent=k;t.location=(0,0,.002);setm(t,pm);WK.append(k)
LT=[]
for j,ch in enumerate('RHYTHM'):o=text(ch,ff('Archivo'),.5,.03,.003);place(o,(.5,.5,0),(0,0,0));o.parent=WK[4+j];o.location=(0,-1.1,.004);setm(o,INK);LT.append(o)
WP={0:0,2:1,4:2,5:3,7:4,9:5,11:6}
def keyof(p):
    while p<60:p+=12
    while p>83:p-=12
    o,pc=(p-60)//12,p%12
    while pc not in WP:pc-=1
    return o*7+WP[pc]
NT={}
for bt,d,p,v in PIANO:
    if bt<60:NT.setdefault(keyof(p),[]).append((bt,d,v/127))
def press(b,L):
    v=0.
    for t,d,ve in L:
        if t<=b<t+d+.3:v=max(v,ve*(back((b-t)/.12,2.) if b<t+d+.1 else 1-sm((b-t-d-.1)/.2)))
    return v
TOP={}
for bt,d,p,v in PIANO:
    if 33<=bt<60:TOP[bt]=max(TOP.get(bt,0),p)
TL=sorted(TOP.items());B=redball(.3);kx=lambda p:(keyof(p)-NW/2+.5)*KWd
cam=camera(60);E0=Vector((0,0,W*60/36))
def pre(g):
    b=g/SPB;f=sm((b-32.9)/.9);pmx.inputs[0].default_value=f;pipemit(pm,.8*(1-f));pipset(ptx,'silence',g)
for g in range(G0-6,G1+24):
    b=g/SPB;H=[]
    for i,k in enumerate(WK):h=UP*press(b,NT.get(i,[]))-.9*cl((31.98-b)/.1);H.append(h);k.location.z=h;key(k,g,'location')
    for j,o in enumerate(LT):stamp(o,g,b,33+.125*j,.004,.14,1.6)
    if b<33:B.location=(0,-Hh/2-3,3)
    else:
        i=max([k for k,(t,p) in enumerate(TL) if b>=t],default=-1);t0,p0=TL[i] if i>=0 else (33.,72);t1,p1=TL[i+1] if i+1<len(TL) else (t0+1.5,p0);u=cl((b-t0)/max(t1-t0,1e-6));x=kx(p0)+(kx(p1)-kx(p0))*u;ci=int(min(max(round(x/KWd+NW/2-.5),0),NW-1))
        B.location=(x,Hh*.22,max(H[ci],0)+.3+.02+(1.5*(t1-t0)**.8)*hop(u)+(6*(1-eo((b-33)/.5)) if i<0 else 0))
    key(B,g,'location')
    u=cl((b-32)/8);v=sm((b-32.6)/2.2);camblend(cam,E0,QDOWN,orbit((0,.2,.3),15.6-1.2*u,-32+26*sm(u),30+5*u),(0,.2,.3),v);key(cam,g)
area((-6,-4,9),(0,0,0),1500,6,(1.,.94,.86));area((7,-7,6),(0,0,0),450,8,(.85,.9,1.));area((0,2,12),(0,0,0),200,14)
print('BUILT s07',round(time.time()-T0,1),flush=True);render(S,G0,G1,pre,tag='rhythm',mpost=20)
