# 11  TRY NOT TO NOD - cut to FUNK 130 (130.61 bpm): five kicks a bar at beats 0, 1, 2, 2.75, 3.5 ; every hit moves the type
from eng import *
P_.FONT='Anton-Regular.ttf';SPB=3600/130.61;END=35.0;CUTS=(4,8,12,16,20,24,32)
INK=hexc('0F0E11');CR=hexc('F3ECDD');RED=hexc('E8281E');YE=hexc('FFD21A')
KK=lambda s:[s,s+1,s+2,s+2.75,s+3.5]
def nodf(u):return 0. if u<=0 or u>=1 else sin(pi*u**.55)**1.4
def shake(b,ts,amp=.13):return sum(amp*exp(-(b-t)*6)*cos((b-t)*26) for t in ts if 0<=b-t<1.2)
def punch(b,ts,amp=.7):return sum(amp*exp(-(b-t)*5) for t in ts if 0<=b-t<1.5)
def nodline(w,a,x,yb,z,h,d,c,**k):                    # a line of type that nods forward about its own baseline
    M=RX(a);return text(w,M,np.array([x,yb,z])+M@np.array([0,-h/2,0]),h,d,c,**k)
def s1(cv,b):                                          # TRY / NOT / TO / NOD.  then the whole block nods
    cv.clear(INK);P_.DARK=hexc('3B3631');M=RX(.55*nodf((b-3.5)/.5));cam=orb((0,shake(b,KK(0)),0),13.4-.12*b-punch(b,KK(0)),.24-.12*b,.05);I=[]
    for (w,t),y in zip((('TRY',0),('NOT',1),('TO',2),('NOD.',2.75)),(-4.5,-1.5,1.5,4.5)):
        if b<t:continue
        e=eo(b,t,t+.16,3);I+=text(w,M,M@np.array([0,y,0])+np.array([0,0,-7*(1-e)]),2.5,.85,YE if w=='NOD.' else CR,bg=INK)
    draw(cv,cam,I)
def s2(cv,b):                                          # count the kicks: a slab that turns to the next number on every hit
    cv.clear(RED);P_.DARK=hexc('5E0D09');k=KK(4);i=sum(b>=t for t in k)-1;t=k[i];e=eo(b,t,t+.24,4)
    M=RY((1-e)*(pi/2)*(1 if i%2 else -1)+.10*sin((b-4)*1.1))@RX(.20*nodf((b-t)/.5))
    cam=orb((0,shake(b,k),0),13.4-punch(b,k),0,.07);draw(cv,cam,text(str(i+1),M,(0,0,0),5.8,1.7,CR,bg=RED))
def s3(cv,b):                                          # a wall that says DON'T MOVE and moves on every kick
    cv.clear(CR);P_.LIGHT=hexc('F3ECDD');P_.DARK=hexc('5E0D09');k=KK(8);n=sum(eo(b,t,t+.18,4) for t in k if b>=t);cam=orb((0,shake(b,k,.08),0),14.2-punch(b,k,.5),.42-.05*(b-8),.10,-.05);I=[]
    wd=LINE("DON'T MOVE")[1]*1.5+1.5
    for r in range(-3,4):
        dr=1 if r%2 else -1;x0=dr*(.9*n-2.6)+dr*14*(1-eo(b,8,8.22,4))
        for j in(-1,0,1):I+=text("DON'T MOVE",I3,(x0+j*wd,r*2.3,0),1.5,.55,RED if r==0 else INK,bg=CR)
    draw(cv,cam,I)
def s4(cv,b):                                          # STILL / NOT / MOVING?  -> no kick: everything trembles and the camera backs away
    cv.clear(INK);P_.DARK=hexc('3B3631');r=sm(b,15,16);cam=orb((0,shake(b,[12,13,14]),0),12.4+5.5*ei(b,14.9,16,2)-punch(b,[12,13,14]),.10*sin((b-12)*.7),.05,.05*r*sin(b*41));I=[]
    for n,((w,t),y) in enumerate(zip((('STILL',12),('NOT',13),('MOVING?',14)),(-2.7,0,2.7))):
        if b<t:continue
        e=eo(b,t,t+.18,4);dr=1 if n%2 else -1;j=.16*r;I+=text(w,I3,(dr*10*(1-e)+j*sin(b*97+n*2),y+j*sin(b*83+n),0),2.1,.7,mixc(CR,YE,r),bg=INK)
    draw(cv,cam,I)
def s5(cv,b):                                          # LIAR. - and now the word itself nods on every kick
    cv.clear(YE);P_.LIGHT=hexc('FFF3C4');k=KK(16);a=.50*sum(nodf((b-t)/.5) for t in k[1:]);e=eo(b,16,16.16,3)
    cam=orb((0,-.2+shake(b,k,.16),0),13.6-.10*(b-16)-punch(b,k,.9),.26-.13*(b-16),.07);I=nodline('LIAR.',a,0,1.6,-9*(1-e),3.2,1.1,INK,bg=YE);I[-1].c=RED;draw(cv,cam,I)
def s6(cv,b):                                          # everybody nods: a field of NODs, the wave runs away from you
    cv.clear(RED);P_.DARK=hexc('5E0D09');P_.LIGHT=hexc('F3ECDD');k=KK(20);cam=orb((0,-.4+shake(b,k,.10),7.5+.55*(b-20)),17.5-punch(b,k,.8),.16*sin((b-20)*.8),.40);I=[]
    for r in range(9):
        for c in(-1,0,1):
            a=.80*sum(nodf((b-t-.07*r)/.5) for t in k);I+=nodline('NOD',a,c*3.7,.75,r*3.1,1.5,.5,CR if (r+c)%2 else INK,bg=RED)
    draw(cv,cam,I)
W5=('YOUR','HEAD','IS','STILL','GOING.')
def s7(cv,b):                                          # a staircase, one step per kick; then all of it nods while the camera backs out
    cv.clear(INK);P_.DARK=hexc('3B3631');k=KK(24);k2=KK(28);P=[np.array([0,2.5*i,2.6*i]) for i in range(5)];T=P[0].copy()
    for i in range(1,5):T=T+(P[i]-P[i-1])*eo(b,k[i],k[i]+.2,4)
    u=sm(b,28,28.7);T=T+(P[2]-T)*u;cam=orb(T+np.array([0,shake(b,k2,.10),0]),11.5+6.5*u-punch(b,k2,.6),.40-.10*(b-24),.14-.04*u);I=[];cur=sum(b>=t for t in k)-1
    for i,w in enumerate(W5):
        if b<k[i]:continue
        e=eo(b,k[i],k[i]+.16,3);a=.60*sum(nodf((b-t-.06*i)/.5) for t in k2);I+=nodline(w,a,0,P[i][1]+.9-6*(1-e),P[i][2],1.8,.65,YE if (i==cur and b<28) or (b>=28 and i==4) else mixc(CR,INK,.5*(1-u)),bg=INK)
    draw(cv,cam,I)
def s8(cv,b):                                          # YOU / NODDED.
    cv.clear(INK);P_.DARK=hexc('5A4A08');e=eo(b,32,32.16,3);a=.45*nodf((b-33)/1.0);cam=orb((0,shake(b,[32],.2),0),13.8-.2*(b-32)-punch(b,[32],1.2),.10,.05);I=[]
    for w,y in(('YOU',-1.55),('NODDED.',1.55)):M=RX(a);I+=text(w,M,M@np.array([0,y,0])+np.array([0,0,-8*(1-e)]),2.3,.8,YE,bg=INK)
    draw(cv,cam,I)
def scene(cv,b):
    for t,f in((4,s1),(8,s2),(12,s3),(16,s4),(20,s5),(24,s6),(32,s7),(99,s8)):
        if b<t:return f(cv,b)
def sub(b):return 6
if __name__=='__main__':main()
