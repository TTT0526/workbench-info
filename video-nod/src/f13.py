# 13  TRY NOT TO NOD - everything drawn by code, cut to FUNK 130 (kicks on beats 0,1,2,2.75,3.5 of every bar).
# type + pictograms + little machines ; split bands, a grid built on the snare roll, push cuts, type as a window, curtains.
from f11 import *
import f11
SPB=f11.SPB;END=35.0;CUTS=(4,8,12,15,16,17,20,24,32)
def ori(p):p=np.asarray(p,float);A=(p[:,0]*np.roll(p[:,1],-1)-np.roll(p[:,0],-1)*p[:,1]).sum();return p if A>0 else p[::-1].copy()
def circ(r,cx=0,cy=0,n=40):a=np.arange(n)*2*pi/n;return ori(np.stack([cx+r*np.cos(a),cy+r*np.sin(a)],1))
def rect(w,h,cx=0,cy=0):return ori(np.array([[-w/2,-h/2],[w/2,-h/2],[w/2,h/2],[-w/2,h/2]])+[cx,cy])
BODY=ori(np.stack([1.1*np.cos(np.linspace(0,pi,24)),-1.1*np.sin(np.linspace(0,pi,24))],1));HEAD=circ(.62)
def person(x,yb,z,s,a,cb,ch,d=.5,**k):                 # pictogram: shoulders + a head that really tips forward
    M=RX(a);pv=np.array([x,yb-1.1*s,z]);return [It([BODY*s],I3,(x,yb,z),d*s,cb,**k),It([HEAD*s],M,pv+M@np.array([0,-.85*s,0]),d*s,ch,**k)]
def part(poly,ang,pivot,off,c,d=.5,**k):               # flat part turned in the picture plane about a pivot
    M=RZ(ang);return It([poly],M,np.array([pivot[0],pivot[1],0.])+M@np.array([off[0],off[1],0.]),d,c,**k)
def fill(cv,col,r=None):cv.drawRect(skia.Rect.MakeLTRB(*(r or (0,0,W,H))),skia.Paint(Color=col))
def panel(cv,r,col,fn):                                # a window with its own camera
    cv.save();cv.clipRect(skia.Rect.MakeLTRB(*r));fill(cv,col,r);cv.translate((r[0]+r[2])/2-W/2,(r[1]+r[3])/2-H/2);fn(cv);cv.restore()
def s1b(cv,b):                                         # TRY / NOT / TO / NOD.
    cv.clear(INK);P_.DARK=hexc('3B3631');M=RX(.55*nodf((b-3.5)/.5));cam=orb((0,shake(b,KK(0)),0),13.4-.12*b-punch(b,KK(0)),.24-.12*b,.05);I=[]
    for (w,t),y in zip((('TRY',0),('NOT',1),('TO',2),('NOD.',2.75)),(-4.5,-1.5,1.5,4.5)):
        if b<t:continue
        e=eo(b,t,t+.16,3);J=text(w,M,M@np.array([0,y,0])+np.array([0,0,-7*(1-e)]),2.5,.85,CR,bg=INK)
        if w=='NOD.':J[-1].c=RED
        I+=J
    draw(cv,cam,I)
def s2b(cv,b):                                         # one head. it holds out a little less on every kick
    cv.clear(INK);P_.DARK=hexc('3B3631');k=KK(4);amp=(.25,.45,.65,.85,1.05);a=sum(amp[i]*nodf((b-t)/.55) for i,t in enumerate(k));e=eo(b,4,4.2,3)
    cam=orb((0,-.9+shake(b,k),0),14.6-punch(b,k)-5*(1-e),.26-.13*(b-4),.16);I=person(0,2.6,0,2.6,a,CR,RED,bg=INK)
    i=sum(b>=t for t in k)-1;q=k[i];f=eo(b,q,q+.24,4);M=RY((1-f)*(pi/2)*(1 if i%2 else -1));I+=text(str(i+1),M,(0,5.6,0),2.4,.8,YE,bg=INK);draw(cv,cam,I)
def s3b(cv,b):                                         # DON'T MOVE : three bands, each kick shoves them and the heads give in
    k=KK(8);n=sum(eo(b,t,t+.18,4) for t in k if b>=t);inn=1-eo(b,8,8.22,4);amp=(0.,.3,.5,.75,1.);a=sum(amp[i]*nodf((b-t)/.5) for i,t in enumerate(k))
    def row(cb,ch,dr,bg):
        def f(cv):
            P_.DARK=hexc('3B3631');P_.LIGHT=hexc('F3ECDD');I=[]
            for j in range(-3,4):I+=person(j*2.9+dr*(.36*n-.9),1.75,0,1.25,a*(1+.15*sin(j*2.1)),cb,ch,bg=bg)
            draw(cv,orb((0,0,0),13.8,.10*dr,.16),I)
        return f
    def mid(cv):P_.DARK=hexc('5E0D09');h=8.6/LINE("DON'T MOVE")[1];draw(cv,orb((0,0,0),14.2,.10,0),text("DON'T MOVE",I3,(-(.36*n-.9),0,0),h,.6,RED,bg=CR))
    for r,col,fn,dr in(((0,0,W,640),RED,row(CR,INK,1,RED),1),((0,640,W,1280),CR,mid,-1),((0,1280,W,H),INK,row(CR,RED,1,INK),1)):
        cv.save();cv.translate(dr*W*inn,0);panel(cv,r,col,fn);cv.restore()
    if inn>0:pass
CELLS=[(RED,CR,INK),(CR,INK,RED),(INK,CR,RED),(RED,CR,INK),(CR,INK,RED),(INK,CR,RED),(RED,CR,INK),(CR,INK,RED)];CW,CH=500,430
def cellr(i,s=1.):cx=27+CW/2+(i%2)*(CW+26);cy=61+CH/2+(i//2)*(CH+26);return (cx-CW*s/2,cy-CH*s/2,cx+CW*s/2,cy+CH*s/2)
def grid(cv,b,ks,build=False):
    cv.clear(INK if not build else hexc('1B1A1E'))
    for i,(bg,cb,ch) in enumerate(CELLS):
        t=15+i*.125
        if build and b<t:continue
        s=.5+.5*eo(b,t,t+.10,3) if build else 1.;a=.95*sum(nodf((b-q-.05*(i//2)-.03*(i%2))/.5) for q in ks)
        def f(cv,bg=bg,cb=cb,ch=ch,a=a):P_.DARK=hexc('3B3631');P_.LIGHT=hexc('F3ECDD');draw(cv,orb((0,-.25,0),10.6-.5*punch(b,ks,1.),.12*(1 if i%2 else -1),.16),person(0,1.25,0,1.0,a,cb,ch,bg=bg))
        panel(cv,cellr(i,s),bg,f)
def s5b(cv,b):                                         # LIAR. the whole grid nods, the wave runs down
    k=KK(16);grid(cv,b,k);cv.drawRect(skia.Rect.MakeLTRB(0,0,W,H),skia.Paint(Color=skia.Color(15,14,17,70)))
    P_.DARK=hexc('4A3A06');a=.50*sum(nodf((b-q)/.5) for q in k[1:]);e=eo(b,16,16.16,3);I=nodline('LIAR.',a,0,1.6,-9*(1-e),3.3,1.1,YE,bg=INK);I[-1].c=RED
    draw(cv,orb((0,-.2+shake(b,k,.16),0),13.6-punch(b,k,.9),.20-.10*(b-16),.07),I)
# ---- five little machines that nod, one per kick
def metronome(m):
    th=-.5+1.0*m;return [It([ori([[-1.25,0],[1.25,0],[.42,-3.7],[-.42,-3.7]])],I3,(0,0,0),.9,YE),part(rect(.14,4.3),th,(0,-.5),(0,-1.85),CR,1.0),part(circ(.46),th,(0,-.5),(0,-3.0),RED,1.15)]
def lamp(m):
    a1=-.38;el=RZ(a1)@np.array([0,-2.5,0])+np.array([-.4,-.3,0]);a2=1.05+.62*m;hd=el+RZ(a2)@np.array([0,-2.3,0])
    return [It([rect(2.0,.3)],I3,(-.2,-.15,0),.9,CR),part(rect(.2,2.6),a1,(-.4,-.3),(0,-1.25),CR),part(rect(.2,2.4),a2,el[:2],(0,-1.15),CR),
            part(ori([[-.3,0],[.3,0],[.85,.95],[-.85,.95]]),a2-1.25,hd[:2],(0,.1),CR,.9),part(circ(.34),a2-1.25,hd[:2],(0,1.25),YE,.7)]
def pump(m):
    th=-.24+.56*m;P=(0,-2.7);return [It([ori([[-1.2,0],[-.8,0],[0,-2.2],[.8,0],[1.2,0],[0,-3.0]])],I3,(0,0,0),.7,INK),part(rect(4.6,.34),th,P,(0,0),INK,.9),
            part(circ(.62),th,P,(2.3,.3),RED,1.05),part(rect(1.0,1.0),th,P,(-2.1,.45),INK,1.0),It([rect(5.4,.16)],I3,(0,.08,0),1.2,INK)]
def bird(m):
    th=-.28+1.5*m;P=(0,-2.5);return [part(rect(.17,2.75),.30,P,(0,1.3),INK,.5),part(rect(.17,2.75),-.30,P,(0,1.3),INK,.5),It([rect(2.6,.16)],I3,(0,.08,0),1.0,INK),
            part(rect(.2,3.5),th,P,(0,-.45),INK,.6),part(circ(.52),th,P,(0,-2.25),RED,.95),part(ori([[.4,-.17],[1.15,0],[.4,.17]]),th-.0,P,(0,-2.25),INK,.4),part(circ(.44),th,P,(0,1.25),INK,.8)]
def hammer(m):
    th=-.55+1.55*m;P=(-1.5,0);return [part(rect(.26,3.3),th,P,(0,-1.65),CR,.5),part(rect(1.5,.8),th,P,(0,-3.2),RED,.9),It([rect(.14,1.0-.45*m)],I3,(1.2,-.5+.225*m,0),.14,YE),It([rect(5.2,.16)],I3,(0,.08,0),1.2,CR)]
SHOTS=((20,metronome,INK,CR,'3B3631'),(21,lamp,RED,CR,'5E0D09'),(22,pump,CR,INK,'5E0D09'),(22.75,bird,YE,INK,'5E0D09'),(23.5,hammer,INK,CR,'3B3631'))
def shot(cv,i,b):
    t,fn,bg,tc,dk=SHOTS[i];fill(cv,bg);P_.DARK=hexc(dk);P_.LIGHT=hexc('F3ECDD');m=eo(b,t,t+.14,3)-.18*nodf((b-t-.14)/.5) if fn in(metronome,hammer) else nodf((b-t+.02)/.62)
    I=fn(m);[setattr(q,'bg',bg) for q in I];draw(cv,orb((0,-1.2,0),9.9-.6*punch(b,[t],1.),.16*(1 if i%2 else -1),.06),I+nodline('NOD.',.6*nodf((b-t)/.5),0,4.3,0,1.6,.55,tc,bg=bg))
def s6b(cv,b):
    i=sum(b>=s[0] for s in SHOTS)-1;t=SHOTS[i][0];e=eo(b,t,t+.16,3) if i>0 else 1.;dr=1 if i%2 else -1
    if e<.999:cv.save();cv.translate(-dr*W*e,0);shot(cv,i-1,b);cv.restore()
    cv.save();cv.translate(dr*W*(1-e),0);shot(cv,i,b);cv.restore()
# ---- the crowd, seen through the words, then the curtains open
def crowd(cv,b):
    k=KK(24)+KK(28);cv.clear(YE);P_.DARK=hexc('5A4A08');P_.LIGHT=hexc('F3ECDD');u=sm(b,28.3,31.5);cam=orb((0,3.2+shake(b,KK(28),.10),9+5*u),17.5+4*u-punch(b,KK(28),.7),.12*sin((b-24)*.6),.74-.26*u);I=[]
    for r in range(0,17):
        for c in range(-6,7):
            a=sum((.45 if t<28 else .95)*nodf((b-t-.06*r)/.5) for t in k);I+=person(c*2.75+(1.375 if r%2 else 0),4.6,r*3.0-4,1.05,a,INK,RED if (r*7+c*3)%5 else CR,bg=YE)
    draw(cv,cam,I)
def rows():
    L=[];y=0
    for w in W5:h=min(300.,940/LINE(w)[1]);L.append([w,y+h/2,h]);y+=h+44
    y-=44
    for q in L:q[1]+=(H-y)/2-H/2
    return L
def layer(fn,clear=skia.ColorTRANSPARENT):
    s=skia.Surface(W,H)
    with s as c:c.clear(clear);fn(c)
    return s.toarray(colorType=skia.kBGRA_8888_ColorType)
INKb=np.array([17,14,15],np.float32)
def render(b,ox,oy):
    if not 24<=b<28.75:return None
    k=KK(24);R=rows();bg=layer(lambda c:crowd(c,b))[:,:,:3]
    def m(cv):
        I=[]
        for (w,y,h),t in zip(R,k):
            if b>=t:s=1+.30*(1-eo(b,t,t+.14,3));I+=text(w,I3,(0,y/100,0),h/100*s,0,hexc('FFFFFF'))
        draw(cv,orb((0,0,0),15,0,0),I)
    A=255-layer(m)[:,:,3]
    if b>=28:
        S=np.zeros_like(A);ed=[0]+[int((R[i][1]+R[i+1][1])/2+H/2) for i in range(4)]+[H]
        for i in range(5):
            dx=int(W*eo(b,28+.05*i,28.5+.05*i,3))
            if dx<W:
                if i%2:S[ed[i]:ed[i+1],dx:]=A[ed[i]:ed[i+1],:W-dx]
                else:S[ed[i]:ed[i+1],:W-dx]=A[ed[i]:ed[i+1],dx:]
        A=S
    a=A[:,:,None].astype(np.float32)*(1/255);return (bg*(1-a)+INKb*a).astype(np.uint8)
def s8b(cv,b):                                         # YOU / NODDED.
    cv.clear(INK);P_.DARK=hexc('3B3631');e=eo(b,32,32.16,3);a=.45*nodf((b-33)/1.0);cam=orb((0,shake(b,[32],.2),0),13.8-.2*(b-32)-punch(b,[32],1.2),.10,.05);I=[]
    for w,y in(('YOU',-1.55),('NODDED.',1.55)):
        M=RX(a);J=text(w,M,M@np.array([0,y,0])+np.array([0,0,-8*(1-e)]),2.3,.8,CR,bg=INK)
        if w[-1]=='.':J[-1].c=RED
        I+=J
    draw(cv,cam,I)
def scene(cv,b):
    if b<4:return s1b(cv,b)
    if b<8:return s2b(cv,b)
    if b<12:return s3b(cv,b)
    if b<15:return s4(cv,b)
    if b<16:return grid(cv,b,(),True)
    if b<17:return s5(cv,b)
    if b<20:return grid(cv,b,(17,18,18.75,19.5))
    if b<24:return s6b(cv,b)
    if b<32:return crowd(cv,b)
    return s8b(cv,b)
def sub(b):return 3 if 24<=b<28.75 else 5
if __name__=='__main__':main()
