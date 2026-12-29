# FORM  (beats 4-8): one word, five bodies - paper, block, balloon, shell, slices. Bright studio, 3/4 view.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
G0,G1=55,110;S=reset();setup(S);FN='ArchivoBlack-Regular.ttf';CAP=1.25
floor=plane(200);setm(floor,M('floor',(.50,.52,.56),.95,spec=.2));world((.95,.97,1.),.30)
area((-7,3,9),(0,0,0),3600,7,(1.,.95,.88));area((8,-6,5),(0,0,0),900,10,(.85,.92,1.))
W=M('clay',(.86,.85,.83),.7,spec=.25);C=M('latex',(.62,.035,.03),.34,coat=.3);K=M('ink',(.03,.03,.035),.5)
def form(i):
    if i==0:o=text('FORM',FN,CAP,.03,.004);setm(o,K)
    elif i==1:o=text('FORM',FN,CAP,1.15,.02);setm(o,W)
    elif i==2:o=text('FORM',FN,CAP,.22,.15,bres=8,offset=-.085,res=16);setm(o,C);only(o);bpy.ops.object.shade_smooth()
    elif i==3:
        o=text('FORM',FN,CAP,1.0,0,fill=False);m=o.modifiers.new('s','SOLIDIFY');m.thickness=.035;m.offset=0;only(o);bpy.ops.object.modifier_apply(modifier='s');setm(o,W)
    else:
        o=text('FORM',FN,CAP,.055,.006);m=o.modifiers.new('a','ARRAY');m.count=8;m.use_relative_offset=False;m.use_constant_offset=True;m.constant_offset_displace=(0,0,.15);only(o);bpy.ops.object.modifier_apply(modifier='a');setm(o,W)
    return place(o,(.5,.5,0))
F=[form(i) for i in range(5)];lo,hi=bbl(F[1]);wd=hi[0]-lo[0];R=.2;B=redball(R);BX=(wd/2+R+.18,-CAP/2+R)
cam=camera(60);T=KK(4)
def frame(g):
    b=g/SPB;k=max([i for i,t in enumerate(T) if b>=t-.12],default=0)
    for i,o in enumerate(F):
        if i==k:s=back((b-(T[i]-.02))/.3) if i else 1.
        elif i==k-1 or(i==k and 0):s=0.
        else:s=0.
        if i==k-1:s=0.
        if i+1<5 and i==max([j for j,t in enumerate(T) if b>=t],default=0) and b>T[i+1]-.12:s=1-eo((b-(T[i+1]-.12))/.12)
        o.scale=(1,1,max(s,.0005));o.hide_render=s<=.001;key(o,g,'scale','hide_render')
    B.location=(BX[0],BX[1],R+.55*sum(hop((b-(t-.42))/.42) for t in T[1:])+2.6*(1-cl((b-3.85)/.35))**2+3.*cl((b-7.7)/.3)**2);key(B,g,'location')
    az=-20+40*sm((b-4)/4);e=orbit((.15,0,.35),12.6-.5*sm((b-4)/4),az,46);look(cam,e,(.15,0,.35));key(cam,g)
for g in range(G0-14,G1+22):frame(g)
print('BUILT s2',round(time.time()-T0,1),flush=True);render(S,G0,G1,tag='form',mpre=12,mpost=18)
