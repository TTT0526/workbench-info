# WORDS THAT DO WHAT THEY SAY. python3 w.py out [f0 f1 | b1+b2+..]   time unit = beats (120 bpm)
import skia,numpy as np,math,sys,os,cv2,random
from math import sin,cos,pi,tau,exp
from functools import lru_cache
from multiprocessing import Pool
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
W,H,FPS,SPB,END=1080,1920,60,60*60/110,48
SW=[(6,12),(18,20),(38,40)]          # these scenes step on the swung off-beat (.64)
def swing(b):
    if not any(a<=b<z for a,z in SW):return b
    k=math.floor(b);u=b-k;return k+(.5*u/.64 if u<.64 else .5+.5*(u-.64)/.36)
hexc=lambda h:skia.Color(int(h[:2],16),int(h[2:4],16),int(h[4:],16))
PA,IN,RE,YE,BL=[hexc(h) for h in('EFE6D4','151311','D63A20','F0AC24','1D4E6B')]
mixc=lambda a,b,t:skia.Color(*[int(round(f(a)+(f(b)-f(a))*min(1,max(0,t)))) for f in(skia.ColorGetR,skia.ColorGetG,skia.ColorGetB)])
cl=lambda x,a=0,b=1:min(b,max(a,x))
sm=lambda t,a,b:(lambda u:u*u*(3-2*u))(cl((t-a)/(b-a)))
eo=lambda t,a,b,p=4:1-(1-cl((t-a)/(b-a)))**p
ei=lambda t,a,b,p=3:cl((t-a)/(b-a))**p
def spr(t,k=7,w=22):return 0 if t<0 else exp(-t*k)*cos(t*w)        # 1 at t=0, rings down to 0
# ---------- type: glyph outlines as dense polylines, cap height 1, y down, baseline at 1
TT=TTFont('anton.ttf');GS=TT.getGlyphSet();CM=TT.getBestCmap();CAP=TT['OS/2'].sCapHeight or 1434
@lru_cache(None)
def glyph(ch):
    p=DecomposingRecordingPen(GS);GS[CM[ord(ch)]].draw(p);C=[];cur=[]
    def seg(a,b):n=max(1,int(math.dist(a,b)/(CAP*.045)));return[(a[0]+(b[0]-a[0])*k/n,a[1]+(b[1]-a[1])*k/n) for k in range(1,n+1)]
    for op,a in p.value:
        if op=='moveTo':cur=[a[0]]
        elif op=='lineTo':cur+=seg(cur[-1],a[0])
        elif op=='qCurveTo':
            q=list(a);s=cur[-1]
            for i in range(len(q)-1):
                c=q[i];e=q[i+1] if i==len(q)-2 else((q[i][0]+q[i+1][0])/2,(q[i][1]+q[i+1][1])/2);cur+=[((1-u)**2*s[0]+2*u*(1-u)*c[0]+u*u*e[0],(1-u)**2*s[1]+2*u*(1-u)*c[1]+u*u*e[1]) for u in[k/7 for k in range(1,8)]];s=e
        elif op=='curveTo':
            s=cur[-1];c1,c2,e=a;cur+=[((1-u)**3*s[0]+3*u*(1-u)**2*c1[0]+3*u*u*(1-u)*c2[0]+u**3*e[0],(1-u)**3*s[1]+3*u*(1-u)**2*c1[1]+3*u*u*(1-u)*c2[1]+u**3*e[1]) for u in[k/9 for k in range(1,10)]]
        elif op=='closePath':cur+=seg(cur[-1],cur[0])[:-1];C.append(np.array(cur)/CAP);cur=[]
    for c in C:c[:,1]=1-c[:,1]
    return C,GS[CM[ord(ch)]].width/CAP
@lru_cache(None)
def word(s):                                     # -> [(contours per letter)], total width ; x normalised to 0..1 over the ink
    x=0;L=[]
    for ch in s:
        if ch==' ':x+=.22;continue
        C,w=glyph(ch);L.append([c+np.array([x,0]) for c in C]);x+=w+.012
    a=min(c[:,0].min() for l in L for c in l);b=max(c[:,0].max() for l in L for c in l);return[[np.stack([(c[:,0]-a)/(b-a),c[:,1]],1) for c in l] for l in L],b-a
def fill(cv,polys,col,aa=True):
    b=skia.PathBuilder() if hasattr(skia,'PathBuilder') else skia.Path()
    for p in polys:b.addPolygon([skia.Point(float(x),float(y)) for x,y in p],True) if hasattr(b,'addPolygon') else b.addPoly([skia.Point(float(x),float(y)) for x,y in p],True)
    q=b.detach() if hasattr(b,'detach') else b;cv.drawPath(q,skia.Paint(Color=col,AntiAlias=aa));return q
def put(cv,s,x,y,w,h,col,fn=None,let=None):      # word stretched into the box x,y,w,h ; let(i,pts)->pts per letter; fn(pts)->pts on pixels
    L,_=word(s);P=[]
    for i,l in enumerate(L):
        for c in l:
            q=c*np.array([w,h])+np.array([x,y])
            if let:q=let(i,q)
            if q is None:continue
            if fn:q=fn(q)
            P.append(q)
    if P:fill(cv,P,col)
def nat(s,w):return w/word(s)[1]                 # natural height for a width
def rot(q,a,cx,cy):c,s=cos(a),sin(a);d=q-np.array([cx,cy]);return np.stack([d[:,0]*c-d[:,1]*s+cx,d[:,0]*s+d[:,1]*c+cy],1)
def lc(s,i,x,w):l=word(s)[0][i];a=min(c[:,0].min() for c in l);b=max(c[:,0].max() for c in l);return x+w*(a+b)/2,w*(b-a)
rect=lambda cv,x,y,w,h,col:cv.drawRect(skia.Rect.MakeXYWH(x,y,w,h),skia.Paint(Color=col,AntiAlias=True))
M=100;WW=W-2*M
# ---------- cracked paper (0-4)
R=random.Random(11);HX,HY=540,1640
RAY=sorted([R.uniform(-pi,0) for _ in range(5)]+[-pi*.93,-pi*.80,-pi*.66,-pi*.5,-pi*.36,-pi*.2,-pi*.06,pi*.2,pi*.5,pi*.8])
def ray(a,k):
    r=random.Random(int(a*1000));P=[(HX,HY)];d=0
    for i in range(11):d+=230;j=r.uniform(-1,1)*(.10 if i else .2);P.append((HX+d*cos(a+j),HY+d*sin(a+j)))
    return P
RAYS=[ray(a,i) for i,a in enumerate(RAY)]
def cells():
    out=[];n=len(RAYS)
    for i in range(n):
        A,B=RAYS[i],RAYS[(i+1)%n]
        for a,b in((0,2),(2,4),(4,6),(6,10)):out.append([A[j] for j in range(a,b+1)]+[B[j] for j in range(b,a-1,-1)])
    return out
CELL=cells()
def paper(cv,b):
    rect(cv,-300,-300,W+600,H+600,PA);h=nat('HEAVY',WW);w=WW
    if b<1:
        d=ei(b,.55,1,2.6);y=300+d*(HY-h-300);sh=sin(b*55)*5*sm(b,.15,.55)*(1-d);st=1+.16*d
        put(cv,'HEAVY',M+sh,y-(st-1)*h,w,h*st,IN)
        for k in(0,1):x=M+90+k*(w-180);rect(cv,x-4+sh*.5,-10,8,max(0,300+16-0+10-900*ei(b,.50,.62,1)),IN)
    else:
        s=.40*spr(b-1,6,20);hh=h*(1-s);put(cv,'HEAVY',M-s*60,HY-hh,w+s*120,hh,IN)
        u=eo(b,1,2,2.4)*.62+.38*eo(b,2,2.6,3)
        for i,P in enumerate(RAYS):
            n=len(P)-1;L=u*n;wd=5+9*sm(b,2,3)
            for k in range(n):
                if k<L:q=P[k+1] if k+1<=L else(P[k][0]+(P[k+1][0]-P[k][0])*(L-k),P[k][1]+(P[k+1][1]-P[k][1])*(L-k));cv.drawLine(P[k][0],P[k][1],q[0],q[1],skia.Paint(Color=IN,AntiAlias=True,StrokeWidth=wd*(1-.06*k),Style=skia.Paint.kStroke_Style,StrokeCap=skia.Paint.kRound_Cap))
        r=random.Random(3);t=(b-1)*.5
        for k in range(34):
            a=-r.uniform(.08,.92)*pi;v=r.uniform(500,1700);x=HX+(r.uniform(-1,1)*420)+v*cos(a)*t*.7;y=HY+v*sin(a)*t+2600*t*t;z=r.uniform(5,17)
            if y<H+40:fill(cv,[rot(np.array([[x-z,y-z*.6],[x+z,y-z],[x+z*.5,y+z]]),t*r.uniform(-14,14),x,y)],IN)
    if b>=2:
        h2=nat('CRACK',WW);k=spr(b-2,9,26);z=1+.10*k
        def lt(i,q):cx,_=lc('CRACK',i,M,WW);j=sm(b,2.45,2.55);g=(-1)**i;return rot(q,g*.045*j+g*.05*sm(b,2.7,2.76),cx,760)+np.array([0,g*14*j])
        put(cv,'CRACK',W/2-WW*z/2,760-h2*z/2,WW*z,h2*z,RE,let=lt)
def s_paper(cv,b):
    if b<3:
        sh=26*exp(-(b-1)*7)*(b>=1)+12*exp(-(b-2)*9)*(b>=2);cv.save();cv.translate(sh*sin(b*97),sh*cos(b*83));paper(cv,b);cv.restore();return
    s_bounce(cv,b);t=(b-3)*.5
    for i,c in enumerate(CELL):
        r=random.Random(i);cx=sum(p[0] for p in c)/len(c);cy=sum(p[1] for p in c)/len(c);dl=.10*cl((cy+300)/2200)*0+.12*r.random()*.5;u=max(0,t-dl)
        x=(cx-HX)*.55*u*1.2;y=-330*u*r.uniform(.6,1.5)+4700*u*u;a=u*r.uniform(-2.6,2.6)
        if cy+y>H+900:continue
        cv.save();cv.translate(cx+x,cy+y);cv.rotate(math.degrees(a));cv.translate(-cx,-cy);b_=skia.PathBuilder() if hasattr(skia,'PathBuilder') else skia.Path();pts=[skia.Point(*p) for p in c];(b_.addPolygon if hasattr(b_,'addPolygon') else b_.addPoly)(pts,True);cv.clipPath(b_.detach() if hasattr(b_,'detach') else b_,doAntiAlias=True);paper(cv,2.99);cv.restore()
# ---------- 4-6 bounce, 6-8 stretch
def s_bounce(cv,b):
    rect(cv,0,0,W,H,YE)
    if b<3.55:return
    h=nat('BOUNCE',WW);G=1240
    def lt(i,q):
        T=4+.25*i;u=(b-T)*.5;cx,_=lc('BOUNCE',i,M,WW);sq=0
        if u<0:y=-(1-(1+u/.23)**2)*1500 if u>-.23 else -1500;y=y if u>-.23 else -1500;st=.12*cl(-u*10)
        else:
            st=0;y=0;t0=0;d=.30;hh=430
            while u>t0+d and d>.05:t0+=d;hh*=.36;d*=.60
            if u<=t0+d:v=(u-t0)/d;y=-4*hh*v*(1-v)
            k=min((abs(u-z) for z in(0,.30,.48)),default=9);sq=.30*exp(-(k/.035)**2)*(1 if u<.2 else .55 if u<.4 else .3)
        up=ei(b,5.72,6.0,2.2)*(1700+90*i);o=q.copy();o[:,1]=G-(G-q[:,1])*(1-sq+st);o[:,0]=cx+(q[:,0]-cx)*(1+sq*.35);o[:,1]+=y-up;return o
    rect(cv,M,G+6,WW*eo(b,3.7,4.2),10,IN);put(cv,'BOUNCE',M,G-h,WW,h,IN,let=lt)
def s_stretch(cv,b):
    rect(cv,0,0,W,H,YE);h0=nat('STRETCH',WW);cy=960;yl=1246+(cy-1246)*0;p=eo(b,6.0,6.25,3);pull=.18*eo(b,6.25,6.6,3)+.30*eo(b,6.75,7.1,3)+.52*eo(b,7.2,7.6,3);h=h0*p*.9+pull*(1640-h0*.9);n=.42*pull
    if b>=7.72:
        u=ei(b,7.72,7.88,2.2);h=h*(1-u)+16*u;n*=1-u
    if b<7.88:
        fn=lambda q:np.stack([W/2+(q[:,0]-W/2)*(1-n*(1-np.abs((q[:,1]-cy)/(h/2+1e-3))**2)*.75),q[:,1]],1);put(cv,'STRETCH',M,cy-h/2,WW,max(h,2),IN,fn=fn)
        if b<6.3:rect(cv,M,1246-(1246-cy)*p,WW*(1-p),10,IN)
        for s in(-1,1):rect(cv,W/2-(130+0*n),cy+s*(h/2+38)-9,260,18,RE) if .02<pull and b<7.74 else None
    else:u=eo(b,7.88,8,2);k=16+u*(H+20);rect(cv,M*(1-u),cy-k/2,W-2*M*(1-u),k,IN)
# ---------- 8-10 roll, 10-12 squeeze, 12-14 faster, 14-16 wait
def s_roll(cv,b):
    rect(cv,0,0,W,H,IN);n=14;RR=760;st=b-8;k=math.floor(st*2);an=(k+eo(st*2-k,0,.75,4)-.0)*tau/n
    z=eo(b,8,8.5,3)
    for i in range(n):
        a=(i*tau/n+an+pi)%tau-pi
        if abs(a)>1.5:continue
        d=tau/n*.86;y0,y1=960+RR*sin(a-d/2)*z,960+RR*sin(a+d/2)*z;q=cos(a);w=WW*(.80+.20*q);f=abs(a)<.2
        put(cv,'ROLL',W/2-w/2,y0,w,max(1,y1-y0),mixc(IN,YE if f else PA,.10+.90*q**1.6))
def s_squeeze(cv,b):
    rect(cv,0,0,W,H,PA);op=eo(b,10,10.4,4);wl=W/2*(1-op)+0;q=.34*eo(b,10.75,11,3)+.30*eo(b,11.25,11.5,3)
    if b>=11.75:q+=(1-q)*ei(b,11.75,12,2.4)
    x=max(wl,q*W/2);tr=sin(b*70)*3*(q>0);w=max(2,(W-2*x)-(2*M*(1-q)*.8));h=nat('SQUEEZE',WW)*(1+2.1*min(q,.8))
    fn=lambda p:np.stack([p[:,0],960+(p[:,1]-960)*(1+.16*q*np.cos((p[:,0]-W/2)/max(w,1)*pi))],1);put(cv,'SQUEEZE',W/2-w/2+tr,960-h/2,w,h,RE,fn=fn);rect(cv,-4,0,x+4,H,IN);rect(cv,W-x,0,x+4,H,IN)
def s_fast(cv,b):
    rect(cv,0,0,W,H,IN);t=b-12;d=(t*.30+.17*t**3.2);n=7;hh=190;gap=44;y0=960-(n*hh+(n-1)*gap)/2;w=hh*word('FASTER')[1];st=w+90;sk=.05+.13*t
    for r in range(n):
        s=1 if r%2 else -1;ph=(s*d*st*(1+.12*r)+r*170)%st;y=y0+r*(hh+gap);e=eo(t,.05*r,.05*r+.25,3)
        for k in range(-2,int(W/st)+3):
            x=k*st+ph-(1-e)*s*900;fn=lambda p:np.stack([p[:,0]-s*(p[:,1]-y-hh/2)*sk,p[:,1]],1);put(cv,'FASTER',x,y,w,hh,YE if r==3 else mixc(IN,PA,(.90-.13*abs(r-3))*(1-.22*t/2)),fn=fn) if -st*1.4<x<W+st*.6 else None
def s_wait(cv,b):
    rect(cv,0,0,W,H,IN);h=84;w=h*word('WAIT')[1]*1.0;x=W/2-(w+110)/2;put(cv,'WAIT',x,960-h/2,w,h,PA)
    for k in range(3):
        T=14.5+.5*k
        if b>=T:s=15*(1+.8*spr(b-T,10,20));rect(cv,x+w+28+k*32,960+h/2-s,s,s,RE)
# ---------- 16-18 drop, 18-20 gravity, 20-22 split, 22-24 echo
def s_drop(cv,b):
    rect(cv,0,0,W,H,RE);u=b-16;z=1+.9*(1-eo(u,0,.16,3))+.07*spr(u-.12,8,24);h=900
    def lt(i,q):
        T=17+.18*i;v=max(0,(b-T))*.5;tr=sin(b*80+i)*4*(T-.25<b<T);cx,_=lc('DROP',i,M,WW);return rot(q,v*(.8 if i%2 else -.8),cx,960)+np.array([tr,8200*v*v])
    put(cv,'DROP',W/2-WW*z/2,960-h*z/2,WW*z,h*z,PA,let=lt)
def s_grav(cv,b):
    rect(cv,0,0,W,H,PA);t=(b-18)*4;TOT=1560;B0=1740
    def lay(k):r=.63;a=[r**i for i in range(k)];s=sum(a);sc=min(TOT-(k-1)*20,430+260*(k-1));return[v/s*sc for v in a] if k else[]
    k=min(7,int(t)+1);u=eo(t-int(t),0,.8,3) if int(t)<7 else 1;A=lay(k-1);Z=lay(k);y=B0
    for i in range(k):
        # newest row lands on top; older rows sag under it
        j=k-1-i;hz=Z[i];ha=A[i] if i<k-1 else hz;h=ha+(hz-ha)*u;dy=0 if i<k-1 else -(1-u)*700;y-=h;put(cv,'GRAVITY',M,y+dy,WW,h,IN if i else RE);y-=20
def s_split(cv,b):
    cutf=lambda x:960+(540-x)*.36
    def half(cv):
        rect(cv,-200,-200,W+400,H+400,RE);z=1+.12*(1-eo(b,20,20.3,3));put(cv,'SPLIT',W/2-WW*z/2,960-520*z,WW*z,1040*z,PA)
    if b<21:half(cv);return
    rect(cv,0,0,W,H,IN);d=46*eo(b,21,21.25,5)+1500*ei(b,21.45,22,2.6);sl=60*eo(b,21,21.3,4)+300*ei(b,21.45,22,2.6)
    for s in(-1,1):
        cv.save();cv.translate(s*sl*.94,s*(d-sl*.34));P=[(-900,cutf(-900)),(2000,cutf(2000)),(2000,s*4000),(-900,s*4000)];g=skia.PathBuilder() if hasattr(skia,'PathBuilder') else skia.Path();(g.addPolygon if hasattr(g,'addPolygon') else g.addPoly)([skia.Point(*p) for p in P],True);cv.clipPath(g.detach() if hasattr(g,'detach') else g,doAntiAlias=True);half(cv);cv.restore()
    if b<21.14:u=(b-21)/.14;cv.drawLine(-50+0*u,cutf(-50),W*1.1*min(1,u*1.6),cutf(W*1.1*min(1,u*1.6)),skia.Paint(Color=YE,StrokeWidth=16*(1-u),AntiAlias=True))
def s_echo(cv,b):
    if b>=22:rect(cv,0,0,W,H,IN)
    n=11
    for k in range(n-1,-1,-1):
        t=b-22-k*.085
        if t<0:continue
        f=k/n;s=.80**(k*.9);y=960+330*sin(t*pi*1.0-pi/2)*(1-.0*f)*eo(t,0,.4,3)*.9-0*k;x=W/2+64*sin(t*pi);w=WW*.86*s*eo(t,0,.18,3)+1;h=520*s;col=YE if k==0 else mixc(IN,PA,.9*(1-f)**1.7);put(cv,'ECHO',x-w/2,y-h/2,w,h,col)
# ---------- 24-26 wave, 26-28 zoom
def s_wave(cv,b):
    rect(cv,0,0,W,H,BL);n=8;hh=150;gap=34;y0=960-(n*(hh+gap)-gap)/2;t=b-24;e=eo(b,24,24.5,3)
    for r in range(n):
        fn=lambda q:np.stack([q[:,0]+26*np.sin(q[:,1]*.006+t*pi+.4)*e,q[:,1]+e*78*np.sin(q[:,0]*.0072-t*pi*1.5+r*.32)],1);put(cv,'WAVE',M+20,y0+r*(hh+gap)+(1-e)*(r+1)*220,WW-40,hh,YE if r==int(t*4)%n else PA,fn=fn)
def s_zoom(cv,b):
    rect(cv,0,0,W,H,BL);h=nat('ZOOM',WW);L=word('ZOOM')[0][1];o=max(L,key=lambda c:np.ptp(c[:,0]));c=min(L,key=lambda c:np.ptp(c[:,0]));cx=M+WW*(c[:,0].min()+c[:,0].max())/2;cy=960
    z=(1-.10*(1-eo(b,26,26.3,3)))*(1+.10*eo(b,26.5,26.75,3)+.14*eo(b,27,27.25,3))*exp(5.2*ei(b,27.2,28,2.0));px=cx+(W/2-cx)*sm(b,27.1,27.7)
    f=lambda q:(q-np.array([cx,cy]))*z+np.array([px,cy]);fill(cv,[f(o*np.array([WW,h])+np.array([M,cy-h/2]))],IN);put(cv,'ZOOM',M,cy-h/2,WW,h,PA,fn=f)
# ---------- 28-36 no music: silence, tick tock, knock, sneak
def s_sil(cv,b):
    rect(cv,0,0,W,H,IN);h=120;w=h*word('SILENCE')[1];od=[3,0,6,1,5,2,4]
    put(cv,'SILENCE',W/2-w/2,960-h/2,w,h,PA,let=lambda i,q:None if b>=28.75+.166*od.index(i) else q)
def s_tick(cv,b):
    rect(cv,0,0,W,H,IN);t=b-30;k=int(t*2);s=-1 if k%2==0 else 1;u=t*2-k;a=s*.30*(1-2*(1-eo(u,0,.34,4))*(k>0))*(1+.10*spr(u-.3,8,26)*(u>.3));w='TICK' if k%2==0 else 'TOCK';px,py=W/2,300
    e=eo(t,0,.12,2);L=rot(np.array([[px-5,py],[px+5,py],[px+5,py+690],[px-5,py+690]]),-a*e,px,py);fill(cv,[L],PA);ww=520;h=nat(w,ww);put(cv,w,px-ww/2,py+690,ww,h,YE if k%2 else PA,fn=lambda q:rot(q,-a*e,px,py));cv.drawCircle(px,py,16,skia.Paint(Color=RE,AntiAlias=True))
KN=[32,32.25,32.5,33,33.25,33.5]
def s_knock(cv,b):
    ang=ei(b,34,34.0001) if b<34 else eo(b,34,34.6,2.4)
    if b>=34:rect(cv,0,0,W,H,YE);s_sneakword(cv,b)
    if ang>=1:return
    def door(cv):
        rect(cv,0,0,W,H,RE);p=sum(exp(-(b-k)*11) for k in KN if b>=k);z=1+.13*p;j=sin(b*120)*10*p
        for x,y,w,h in((90,110,900,560),(90,1250,900,560)):cv.drawRoundRect(skia.Rect.MakeXYWH(x,y,w,h),14,14,skia.Paint(Color=mixc(RE,IN,.28),Style=skia.Paint.kStroke_Style,StrokeWidth=9,AntiAlias=True))
        h=nat('KNOCK',WW);put(cv,'KNOCK',W/2-WW*z/2+j,960-h*z/2,WW*z,h*z,PA);cv.drawCircle(985,1160,26,skia.Paint(Color=YE,AntiAlias=True))
    if b<34:door(cv);return
    c=cos(ang*pi/2);p=.30*sin(ang*pi/2);x=W*c;m=skia.Matrix();m.setPolyToPoly([skia.Point(0,0),skia.Point(W,0),skia.Point(W,H),skia.Point(0,H)],[skia.Point(0,0),skia.Point(x,-H*p),skia.Point(x,H+H*p),skia.Point(0,H)]);cv.save();cv.concat(m);door(cv);rect(cv,0,0,W,H,skia.Color(0,0,0,int(90*ang)));cv.restore()
def s_sneakword(cv,b):
    t=b-34;k=int(t*4);u=t*4-k;x=W+20-(k+eo(u,0,.6,3))*118;h=150;w=h*word('SNEAK')[1];fn=lambda q:q
    def lt(i,q):up=26*sin(pi*cl(u/.6))*((i+k)%2);cx,_=lc('SNEAK',i,x,w);return rot(q,-.10,cx,1500)+np.array([0,-up])
    rect(cv,0,1506,W,8,IN);put(cv,'SNEAK',x,1500-h,w,h,IN,let=lt)
# ---------- 36-38 loud, 38-40 more, 40-42 twist, 42-44 everything
def s_loud(cv,b):
    rect(cv,0,0,W,H,YE);k=math.floor(b*1);u=b-k;g=[.62,.80,1.0][min(2,max(0,int((b-36)*1+.0)))] if b>=36 else .5;p=exp(-u*4.5)
    for j in range(4):
        r=(b-36)-j*.5
        if r>0:q=r*760;cv.drawRoundRect(skia.Rect.MakeXYWH(W/2-300-q*.55,960-260-q,600+q*1.1,520+2*q),60+q*.3,60+q*.3,skia.Paint(Color=mixc(IN,YE,cl(r/1.5)),Style=skia.Paint.kStroke_Style,StrokeWidth=44*max(.0,1-r/1.6)+2,AntiAlias=True)) if r<1.5 else None
    w=WW*(.80+.20*min(1,(b-36)))*(1+.10*p);h=760*(.78+.22*min(1,(b-36)))*(1+.22*p)*(1-0);rect(cv,W/2-w/2-26,960-h/2-26,w+52,h+52,YE);put(cv,'LOUD',W/2-w/2,960-h/2,w,h,RE)
def s_more(cv,b):
    rect(cv,0,0,W,H,PA);k=min(3,int((b-38)*2));u=eo((b-38)*2-k,0,.55,4);n=2**k;pw,ph=940,1660;cw,ch=pw/n,ph/n;gx,gy=26/n**.6,30/n**.6
    for r in range(n):
        for c in range(n):
            x,y=70+c*cw,130+r*ch
            if k:X,Y=70+(c//2)*cw*2,130+(r//2)*ch*2;f=u;x0=X+(x-X)*f;y0=Y+(y-Y)*f;w0=cw*2+(cw-cw*2)*f;h0=ch*2+(ch-ch*2)*f
            else:x0,y0,w0,h0=x,y,cw,ch;q=1+.08*spr((b-38),8,22);
            put(cv,'MORE',x0+gx,y0+gy,w0-2*gx,h0-2*gy,RE if (c*5+r*3+k)%(7 if k>1 else 4)==0 else IN)
def s_twist(cv,b):
    rect(cv,0,0,W,H,IN);n=17;hh=74;gap=22;y0=960-(n*(hh+gap)-gap)/2;t=b-40;e=eo(b,40,40.4,3);O=[]
    for r in range(n):
        a=(t*pi*1.0+(r-n/2)*.26*sm(b,40,40.8));c=cos(a);f=c>=0;w=WW*abs(c);col=mixc(IN,YE if f else RE,.35+.65*abs(c));y=y0+r*(hh+gap)
        if w>4:put(cv,'TWIST',W/2-w/2*1,y+(1-e)*(r-n/2)*160,w,hh,col)
TL=[(4.2,1.7),(6.1,1.5),(8,2),(10.3,1.4),(12.2,1.6),(16,1.9),(18,2),(20.2,1.7),(22.3,1.6),(24.2,1.8),(36,2),(40.3,1.7)]
def s_all(cv,b):
    rect(cv,0,0,W,H,IN);t=b-42;ow,oh=330,440;gx=(W-3*ow)/4;gy=(H-4*oh)/5
    for j,(s,d) in enumerate(TL):
        o=[4,7,1,10,3,5,8,0,6,11,2,9].index(j)*.055;e=eo(t,o,o+.22,3)
        if e<=0:continue
        c,r=j%3,j//3;x=gx+c*(ow+gx)+ow/2;y=gy+r*(oh+gy)+oh/2;z=e*(1+.05*exp(-(b%1)*7));cv.save();cv.translate(x,y);cv.scale(z,z);cv.clipRect(skia.Rect.MakeXYWH(-ow/2,-oh/2,ow,oh),doAntiAlias=True);k=ow/W;cv.scale(k,k);cv.translate(-W/2,-H/2);scene(cv,s+(t%2)*d/2);cv.restore()
# ---------- 44-48 blink and it's gone
def s_blink(cv,b):
    rect(cv,0,0,W,H,PA);k=min(3,int(b-44));s=['BLINK','AND',"IT'S",'GONE'][k];ww=[WW,560,560,WW][k];h=nat(s,ww);z=1+.05*spr(b-44-k-.10,8,20);put(cv,s,W/2-ww*z/2,960-h*z/2,ww*z,h*z,RE if k==3 else IN)
    c=0
    for m in(45,46,47,48):c=max(c,ei(b,m-.13,m,1.6) if b<m else 1-eo(b,m,m+.20,2.2))
    if c>0:
        for sg in(-1,1):
            g=960+sg*(1-c)*1500;xs=np.linspace(-40,W+40,40);yy=g-sg*(1-c)*560*((xs-W/2)/(W/2))**2;fill(cv,[np.concatenate([np.stack([xs,yy+(-sg*3)],1),np.array([[W+40,960+sg*4000],[-40,960+sg*4000]])])],IN)
SC=[(0,s_paper),(4,s_bounce),(6,s_stretch),(8,s_roll),(10,s_squeeze),(12,s_fast),(14,s_wait),(16,s_drop),(18,s_grav),(20,s_split),(22,s_echo),(24,s_wave),(26,s_zoom),(28,s_sil),(30,s_tick),(32,s_knock),(36,s_loud),(38,s_more),(40,s_twist),(42,s_all),(44,s_blink)]
def scene(cv,b):
    f=[s for a,s in SC if a<=b+1e-9][-1];f(cv,b)
G=np.random.default_rng(2).normal(0,1,(H+64,W+64,1)).astype(np.float32);G=cv2.GaussianBlur(G,(0,0),.8)[...,None]*3.0
SUB=14
def frame(i):
    if i/SPB>=END:return np.zeros((H,W,3),np.uint8)
    A=np.zeros((H,W,3),np.float32);bs=int(i/SPB*4+1e-6)
    for k in range(SUB):
        b=(i+(1.0 if 12<=i/SPB<14 else .55)*k/SUB)/SPB;s=skia.Surface(W,H);scene(s.getCanvas(),swing(min(b+1e-6,END-1e-3)));A+=np.asarray(s.toarray(colorType=skia.kBGRA_8888_ColorType))[...,:3]
    A/=SUB;r=np.random.default_rng(i//5);y,x=r.integers(0,64,2);A+=G[y:y+H,x:x+W];return np.clip(A+.5,0,255).astype(np.uint8)
def job(a):
    try:cv2.imwrite(f'{a[0]}/{a[1]:05d}.jpg',frame(a[1]),[1,96,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444])
    except Exception:
        import traceback;print('ERR',a[1]/SPB);traceback.print_exc();raise
if __name__=='__main__':
    o=sys.argv[1];os.makedirs(o,exist_ok=True)
    if len(sys.argv)>2 and '+' in sys.argv[2]:L=[round(float(k)*SPB) for k in sys.argv[2].split('+')]
    else:a,z=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (0,int(END*SPB)+36);L=range(a,z)
    with Pool(4) as p:p.map(job,[(o,i) for i in L],chunksize=8 if len(L)>90 else 1)
    print('ok',len(L))
