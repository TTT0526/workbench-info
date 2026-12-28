# 01  3 A.M. - a night city built out of words; it wakes up, folds over your head, and is switched off
from eng import *
P_.FONT='ArchivoBlack-Regular.ttf'
SKY=hexc('0B1026');BL=hexc('1B2550');ROOF=hexc('7F96F5');GLOW=hexc('FFC24B');WARM=hexc('FF8A3D');MOON=hexc('E9EEFF')
P_.LIGHT=hexc('9FB2FF');P_.DARK=hexc('060918');P_.LITE=.3
SPB=3600/110;END=31;CUTS=()
R0=random.Random(7);UP=RX(-pi/2)
RB=7.5
Z0=[3.0]
def curl(P,k):                                         # the far ground rolls up and over the camera
    if k<=0:return P
    x,y,z=P.T;z0=Z0[0];R=RB/k;u=np.maximum(z-z0,0);a=u/R;r=R+y;return np.stack([x,np.where(z>z0,-R+r*np.cos(a),y),np.where(z>z0,z0+r*np.sin(a),z)],1)
def winfn(seed,on,hh):
    def f(q,ei_):                                      # q: 4 corners of a wall (top edge a->r, bottom b)
        w=np.linalg.norm(q[1]-q[0]);h=np.linalg.norm(q[3]-q[0])
        if w<.16 or h<.3:return None
        mw=q[:,2].mean()
        if mw>30:return None
        nx=max(1,int(w/.17));ny=max(1,int(h/.24));r=random.Random(int(seed*131+ei_));A,B=[],[]
        for j in range(ny):
            for i in range(nx):
                v=r.random();c=r.random()
                if v>.46*on(j/ny,seed+i*.37+j*.11):continue
                u0,u1=(i+.24)/nx,(i+.76)/nx;v0,v1=(j+.22)/ny,(j+.74)/ny;L=lambda u,t:(q[0]*(1-u)+q[1]*u)*(1-t)+(q[3]*(1-u)+q[2]*u)*t
                (A if c<.72 else B).append(np.stack([L(u0,v0),L(u1,v0),L(u1,v1),L(u0,v1)]))
        fg=sm(mw,9,30);return [(mixc(c,SKY,fg),l) for c,l in((GLOW,A),(WARM,B)) if l]
    return f
def tower(C,x,z,h,col,seed,on,k,fog,dy=0):             # outline standing on the ground, height h
    def fn(P):q=P@UP.T+np.array([x,-h/2+dy,z]);return curl(q,k)
    return It(C,None,(0,0,0),h,col,fn=fn,bg=SKY,fog=fog,win=winfn(seed,on,h))
def words(s,x,z,size,h,on,k=0,cam=None,col=ROOF,hs=None):
    I=[]
    for i,(ch,dx) in enumerate(LINE(s,.12)[0]):
        hh=h*(hs(i) if hs else 1)
        if hh<.02:continue
        I.append(tower([q*size for q in GL(ch)[0]],x+dx*size,z,hh,col,sum(map(ord,s))+i*7,on,k,0))
    return I
BLK=[]                                                 # ordinary blocks between the words
for gx in range(-9,10):
    for gz in range(-3,26):
        w,d=R0.uniform(.55,.95),R0.uniform(.55,.95);BLK.append((gx*1.25+R0.uniform(-.1,.1),gz*1.25,w,d,R0.uniform(.5,1.0)*(1+1.5*(R0.random()<.16)),R0.random()))
def fogset(cam,I,a=8,b=26):
    for s in I:
        v=cam.v(s.w(np.zeros((1,2)),0))[0];s.fog=sm(np.linalg.norm(v),a,b)
    return I
def scene(cv,b):
    cv.clear(SKY)
    if b<8:                                            # A. flat letters seen from above ... that turn out to be towers
        u=sm(b,1.6,5.2);g=eo(b,.0,.35);flick=lambda t,s:1 if b>1.0+((s*7.13)%1)*.9 else 0
        pit=-(pi/2-.001)+ (pi/2-.50)*u;cam=orb((0,-.6*u,.1+.5*u),12.6-3.4*u-.10*b,.0+.62*u+.05*max(0,b-5),-pit*1.0,0)
        cam=orb((0,-.6*u,.1+.5*u),12.6-3.0*u-.10*b,.55*u+.06*max(0,b-5),(pi/2-.002)*(1-u)+.50*u,0)
        I=words('3 AM',0,.0,1.55,2.3,flick,col=MOON if False else ROOF)
        e=sm(b,2.0,4.6)
        for x,z,w,d,h,s in BLK:
            if abs(x)<4.6 and abs(z)<1.6 or z>14 or abs(x)>9:continue
            if e*1.25<s*.25+.02:continue
            I.append(tower(RECT(w,d),x,z,h*cl(e*1.25-s*.25),BL,int(s*9999),flick,0,0))
        draw(cv,cam,fogset(cam,I,11,24));return
    if b<16:                                           # B. down the avenue; the city goes to sleep behind the words
        t=b-8;zc=-4+1.62*t+.02*t*t;cam=Cam((.25*sin(t*.6),-1.2,zc),.08*sin(t*.55),-.17,.06*sin(t*.7),1350);off=lambda z:(lambda v,s:1 if (z-zc)>5.4-((s*3.7)%1)*3.2 or b<9.2 else .10)
        I=[]
        for x,z,w,d,h,s in BLK:
            zz=z*1.0
            if abs(x)<1.7 or zz<zc-.6 or zz>zc+19:continue
            I.append(tower(RECT(w,d),x*.95+(.3 if x>0 else -.3),zz,h*1.7+.5,BL,int(s*9999),off(zz),0,0))
        for s,z,sz in(('THE',1.5,1.12),('CITY',6.2,1.15),('SLEEPS',11.2,.74)):
            if zc>z+.4 or z-zc>7.5:continue
            I+=text(s,I3,(0,-2.75,z),sz,.55,MOON,gap=.08,bg=SKY)
        for j in range(-6,40):                         # lane marks
            z=(j*.9)
            if zc-.2<z<zc+14:
                V=cam.v(np.array([[-.05,0,z],[.05,0,z],[.05,0,z+.42],[-.05,0,z+.42]]));V=clip(V)
                if V is not None:path(cv,[cam.p(V)],mixc(ROOF,SKY,.25+.75*sm(z-zc,4,13)))
        draw(cv,cam,fogset(cam,I,6,18));return
    if b<25.5:                                         # C. my head doesn't: everything lights up, and the ground rolls over the camera
        t=b-16;k=.92*sm(b,16.8,22.6);zc=1.62*t*.55;Z0[0]=-3.2;cam=Cam((0,-1.7-1.6*sm(b,16,20),-5.6+.10*t),.05*sin(t*.7),-.14-.50*sm(b,17.2,23.0),.16*sin(t*.3),1250);wave=lambda v,s:1.9 if ((s*5.1+b*.9)%1)<.86 else .2
        I=[]
        for x,z,w,d,h,s in BLK:
            zz=(z+6-zc)%36-7
            if abs(x)<(1.3 if zz<2 else 0) or abs(x)>7.2 or zz>28:continue
            hh=h*(1+.9*eo(b,16+((s*3)%1)*.8,16.6+((s*3)%1)*.8));I.append(tower(RECT(w,d),x*.95,zz,hh,BL,int(s*9999),wave,k,0))
        draw(cv,cam,fogset(cam,I,10,24));I=[]
        for s,t0,y in(('MY',16,-1.2),('HEAD',17,0),("DOESN'T",18,1.2)):
            if b<t0:continue
            e=eo(b,t0,t0+.35,4);Mt=cam.R.T@RY(.16*sin(b*.5))@RX(.06);I+=text(s,Mt,cam.e+cam.R.T@np.array([0,y,7.0-3*(1-e)]),1.02 if s!="DOESN'T" else .70,.34,GLOW,gap=.08,bg=SKY)
        draw(cv,cam,I);return
    # D. turn it off: rows of lights go dark on the beat, one stays
    Z0[0]=3.0;t=b-25.5;cam=orb((0,-1.6,0),11.5-.18*t,.50-.05*t,.30,0);step=sum(b>=q for q in(26.5,27,27.5,28,28.25,28.5,28.75));lim=1-step/7;last=b<31
    I=[];pw=lambda v,s:(1.5 if v>1-lim+.001 else 0) if step else 1.5
    for s,y,z in(('TURN',0,2.1),('IT',0,0.0),('OFF',0,-2.1)):I+=[q for q in words(s,0,z,1.45,1.9,pw)]
    for x,z,w,d,h,s in BLK:
        z=z-8
        if abs(x)<3.7 and abs(z)<3.4 or abs(z)>9 or abs(x)>9:continue
        I.append(tower(RECT(w,d),x,z,h,BL,int(s*9999),pw,0,0))
    I=fogset(cam,I,11,24);dk=eo(b,28.9,29.3)*.72
    for s in I:s.fog=s.fog+(1-s.fog)*dk
    draw(cv,cam,I)
    if b>=28.75 and last:
        P=cam.p(cam.v(np.array([[1.36,-1.05,-2.9],[1.52,-1.05,-2.9],[1.52,-.81,-2.9],[1.36,-.81,-2.9]])));path(cv,[P],GLOW)
def sub(b):
    return 6 if b<8 else 7 if b<16 else 6
if __name__=='__main__':main()
