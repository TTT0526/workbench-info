# 08  HOLD ON - a roller coaster whose sleepers are the sentence
from eng import *
P_.FONT='Bungee-Regular.ttf';SPB=3600/110;END=36;CUTS=()
S1=(255,111,97);S2=(255,196,113);RAIL=hexc('FFFFFF');NAVY=hexc('2B1B5A');TXT=hexc('FFFFFF');POLE=hexc('8A3F86');P_.DARK=hexc('5A1E5C');P_.LIGHT=hexc('F7C6D9');P_.LITE=.35
HAZE=hexc('FF9C70')
# ---------- the track: integrate heading/pitch along arc length
DS=.1
def build():
    seg=[(16,0,0,0),(10,.62,0,0),(15,.62,0,0),(7,-.10,0,0),(8,-1.12,0,0),(9,-1.12,0,0),(8,.0,0,0)]  # (length, target pitch, yaw change, roll)
    P=[np.zeros(3)];F=[];U=[];p=0.;y=0.;pos=np.zeros(3);ro=0.
    def step(p,y,ro):
        nonlocal pos
        f=np.array([sin(y)*cos(p),-sin(p),cos(y)*cos(p)]);r=np.array([cos(y),0,-sin(y)]);u=np.cross(f,r);u=u if True else u
        up=-np.cross(r,f) if False else np.array([sin(y)*sin(p)*-1,-cos(p),-cos(y)*sin(p)*-1*-1]);up=np.cross(r,f);up=up/np.linalg.norm(up)
        if up@np.array([0,-1,0])*cos(p)<0:up=-up
        r2=r*cos(ro)+up*sin(ro);u2=up*cos(ro)-r*sin(ro);F.append(f);U.append(u2);pos=pos+f*DS;P.append(pos.copy())
    for L,tp,dy,rr in seg:
        n=int(L/DS);p0=p;y0=y;r0=ro
        for k in range(n):
            u=sm(k/n,0,1);p=p0+(tp-p0)*min(1,u);y=y0+dy*u;ro=r0+(rr-r0)*u;step(p,y,ro)
    n=int(27/DS)                                       # the loop, drifting sideways
    for k in range(n):p=2*pi*k/n;y+=.0;pos=pos+np.array([.012,0,0]);step(p,y,0)
    p=0
    for L,tp,dy,rr in((6,0,0,0),(16,.10,1.0,-.75),(16,-.10,-1.0,.75),(10,0,0,0),(30,0,0,0)):
        n=int(L/DS);p0=p;y0=y;r0=ro
        for k in range(n):u=sm(k/n,0,1);p=p0+(tp-p0)*u;y=y0+dy*u;ro=r0+(rr-r0)*u;step(p,y,ro)
    return np.array(P[:-1]),np.array(F),np.array(U)
PT,FW,UP_=build();RT=np.cross(FW,UP_);RT*=np.sign((RT*np.array([1,0,0])).sum(1)+1e-9)[0];LEN=len(PT)*DS
at=lambda s:min(len(PT)-1,max(0,int(s/DS)))
KT=[(0,2.0),(4,7.5),(8,16.5),(13,31.5),(15.6,39.5),(16.6,45.5),(18.5,63.5),(20.2,77.5),(23.2,99),(27.5,125),(31,141),(34,148.6),(37,149.6)]
from scipy.interpolate import PchipInterpolator
SP=PchipInterpolator([k[0] for k in KT],[k[1] for k in KT])
WORDS=[]                                               # (string, start s, letter size) laid across the track, one word per row
for w,s,h in(('HOLD',8.6,1.0),('ON',11.0,1.25),('GOING',20.5,.82),('UP',23.2,1.25),('UP',25.6,1.25),('UP',28.0,1.25),("DON'T",35.2,.86),('LOOK',37.6,1.0),('DOWN',52.5,1.0),('DOWN',55.5,1.0),('DOWN',58.5,1.0),('DOWN',61.5,1.0),('ROUND',74,.82),('AND',78,1.1),('ROUND',82,.82),('AND',86,1.1),('ROUND',90,.82),('WE',105,1.25),('GO',109,1.25),('AGAIN?',153.0,.95)):WORDS.append((w,s,h))
def scene(cv,b):
    g=skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(0,H)],[skia.Color(*S1),skia.Color(*S2)]) if hasattr(skia,'GradientShader') else None
    s=float(SP(b));i=at(s);f=FW[i];u=UP_[i];r=RT[i];a=at(s+1.6);f2=FW[a]*.55+f*.45;f2/=np.linalg.norm(f2);r2=np.cross(-u,f2) ;r2/=np.linalg.norm(r2)
    if r2@r<0:r2=-r2
    dn=np.cross(f2,r2);dn/=np.linalg.norm(dn)
    if dn@u>0:dn=-dn
    tilt=.20;f3=f2*cos(tilt)+dn*sin(tilt);d3=dn*cos(tilt)-f2*sin(tilt);cam=Cam((0,0,0),0,0,0,1050);cam.R=np.stack([r2,d3,f3]);cam.e=PT[i]+u*(1.25+.03*sin(b*21)*min(1,abs(float(SP(b+.05)-s))*3))-f*.2
    # sky : follows the real horizon
    hz=cam.v(cam.e+np.array([[0,0,1.]]))[0];up=cam.R@np.array([0,-1.,0]);ang=math.atan2(up[0],-up[1]);el=math.asin(max(-1,min(1,f3[1]*-1)))
    cv.clear(skia.Color(*S1));cv.save();cv.translate(W/2,H/2+el*1050);cv.rotate(math.degrees(ang))
    for k in range(24):
        q=k/23;y=-1900+q*1900;cv.drawRect(skia.Rect.MakeXYWH(-2600,y,5200,90),skia.Paint(Color=mixc(skia.Color(*S1),skia.Color(*S2),q**1.3)))
    cv.drawRect(skia.Rect.MakeXYWH(-2600,-2,5200,5000),skia.Paint(Color=mixc(skia.Color(*S2),hexc('FF7E8A'),.45)));cv.drawCircle(260,-250,150,skia.Paint(Color=hexc('FFF0C9'),AntiAlias=True));cv.restore()
    I=[];fog=lambda d:sm(d,14,40)
    k0=int((s-1.0)/1.15)
    for k in range(k0,k0+36):                          # sleepers and rails
        q=k*1.15
        if q<0 or q>LEN-2:continue
        j=at(q);j2=at(q+1.15);c=PT[j];d=np.linalg.norm(c-cam.e);M=np.stack([RT[j],-UP_[j] if False else FW[j]*-1,np.cross(RT[j],-FW[j])],1);fg=fog(d)
        I.append((d,'q',np.array([c+RT[j]*-1.55+FW[j]*.09,c+RT[j]*1.55+FW[j]*.09,c+RT[j]*1.55-FW[j]*.09,c+RT[j]*-1.55-FW[j]*.09])-UP_[j]*.12,mixc(mixc(NAVY,HAZE,.34+.30*sm(abs(float(SP(min(b+.1,END)))-s),.2,.6)),HAZE,fg)))
        for sg in(-1,1):
            for wd,uu,col in((.07,-.03,mixc(RAIL,POLE,.45)),(.05,.02,RAIL)):
                A=c+RT[j]*sg*1.35+UP_[j]*uu;B=PT[j2]+RT[j2]*sg*1.35+UP_[j2]*uu;I.append((d-.02-uu,'q',np.array([A-RT[j]*wd,A+RT[j]*wd,B+RT[j2]*wd,B-RT[j2]*wd]),mixc(col,HAZE,fg)))
        if k%4==0 and UP_[j][1]<-.5:                   # supports
            for sg in(-1,1):
                A=c+RT[j]*sg*1.35-UP_[j]*.15;B=A.copy();B[1]=9;B[0]+=sg*.8;I.append((d+.05,'q',np.array([A-RT[j]*.07,A+RT[j]*.07,B+RT[j]*.07,B-RT[j]*.07]),mixc(POLE,HAZE,fg)))
    for w,ws,h in WORDS:
        if not s-.5<ws<s+34:continue
        j=at(ws);X=RT[j];Z=-UP_[j];Y=np.cross(Z,X);Y=Y if Y@FW[j]<0 else -Y;M=np.stack([X,Y,Z],1);wd=LINE(w,.05)[1];hh=min(h,2.35/wd)*1.0;c=PT[j]+UP_[j]*.10;
        if w=='AGAIN?':M=np.stack([X,-UP_[j],FW[j]],1);c=PT[j]+UP_[j]*.62
        d=np.linalg.norm(c-cam.e)
        K=np.diag([1,1.35,1.])
        for ch,x in LINE(w,.05)[0]:I.append((d-.3,'s',It([v*hh*np.array([1,1.5]) for v in GL(ch)[0]],M,c+X*x*hh,.20,TXT if w not in('UP','DOWN','AGAIN?') else hexc('FFE45C'),bg=HAZE,fog=fog(d)),None))
    for d,t,q,c in sorted(I,key=lambda k:-k[0]):
        if t=='s':solid(cv,cam,q)
        else:
            V=clip(cam.v(q))
            if V is not None:path(cv,[cam.p(V)],c)
def sub(b):return 18 if 14.8<b<31 else 8
if __name__=='__main__':main()
