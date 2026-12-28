# 07  KEEP GOING - a ball plays the sentence like a keyboard, one letter per half beat
from eng import *
P_.FONT='TitanOne-Regular.ttf';SPB=30;END=33;CUTS=()
BG=hexc('CDB7F6');WH=hexc('FBF7FF');SD=hexc('8F6BDB');TX=hexc('3A2175');BALL=hexc('FF4B3E');P_.DARK=hexc('4A2C96');P_.LITE=.2;P_.SIDE=(.30,.14)
HU=[hexc(c) for c in('FFD23F','FF8FB1','5BE0C2','FFB347','7CC6FE','FFD23F')]
ROW=['KEEP','GOING.','YOU ARE','CLOSER','THAN YOU','THINK.'];ST=[1,4,8,12,16,21]
CS=1.06;KEY=[]                                         # (char, x, y, z, time, row)
for r,(w,t) in enumerate(zip(ROW,ST)):
    n=len(w);k=0
    for i,ch in enumerate(w):
        if ch==' ':k+=0;continue
        KEY.append((ch,(i-(n-1)/2)*CS,r*1.15,-r*1.9,t+k*.5,r));k+=1
TM=[k[4] for k in KEY]
def ball(b):
    if b<TM[0]:a=(KEY[0][1]-2.2,KEY[0][2]-5.5,KEY[0][3]);k=KEY[0];u=cl(b/TM[0]);return np.array([a[0]+(k[1]-a[0])*u,a[1]+(k[2]-a[1])*u*u,k[3]]),0,1
    i=max(j for j,t in enumerate(TM) if b>=t);k=KEY[i]
    if i+1<len(KEY):
        n=KEY[i+1];T=n[4]-k[4];u=(b-k[4])/T;h=.62 if T<=.5 else .62+1.25*(T-.4);p=np.array([k[1]+(n[1]-k[1])*u,k[2]+(n[2]-k[2])*u-4*h*u*(1-u),k[3]+(n[3]-k[3])*u]);v=min(u,1-u)*T
        return p,i,v
    u=b-k[4];return np.array([k[1],k[2]-4*1.9*max(0,(u/2.5)*(1-u/2.5)) if u<2.5 else k[2],k[3]]),i,min(u,abs(2.5-u))
def scene(cv,b):
    cv.clear(BG);p,i,v=ball(b);r=KEY[i][5];rr=0.
    for j,t in enumerate(ST[1:]):rr+=sm(b,t-1.05,t+.25)
    fin=sm(b,25.0,27.2);tg=np.array([0,rr*1.15+.1,-rr*1.9]);tg=tg*(1-fin)+np.array([0,3.0,-4.8])*fin
    tg[0]+=p[0]*.16*(1-fin);cam=orb(tg,12.0+6.0*fin+(1-eo(b,0,2))*2,.20-.12*fin+.05*sin(b*.3),.92+.10*fin,0,1500);I=[]
    for j,(ch,x,y,z,t,row) in enumerate(KEY):
        d=b-t;hit=d>=0;pr=.20*exp(-max(d,0)*5)*cos(max(d,0)*9) if hit else 0;w=0
        if b>27:w=-.34*max(0,sin((b-27)*pi-(x*.35+row*.55)))**3*(b<31.5)
        app=eo(b,ST[row]-3.2+abs(x)*.08,ST[row]-2.2+abs(x)*.08,3) if row>1 else 1
        y2=y+pr+w+(1-app)*5
        c=mixc(WH,HU[row],eo(b,t,t+.12)) if hit else WH
        I.append(It(RECT(1.0,1.0),RX(-pi/2),(x,y2+.62+.0,z),1.0,c,bg=BG,fog=1-app))
        g=GL(ch)
        I.append(It([q*.78 for q in g[0]],RX(-pi/2),(x,y2+.12-.05,z),.10,TX,bg=BG,fog=1-app))
    # shelves keep every solid sorted with its own letter: letters go right after their block
    blk=[I[k] for k in range(0,len(I),2)];let=[I[k] for k in range(1,len(I),2)];order=sorted(range(len(blk)),key=lambda k:-np.linalg.norm(blk[k].t-cam.e));done=False;br=.30
    def dball():
        sq=max(0,1-v/.10)*.34*(b>=TM[0]);c=cam.p(cam.v(np.array([p+np.array([0,.12-br*(1-sq*.6),0])])))[0];z=cam.v(np.array([p]))[0,2];R=cam.f*br/z;cv.save();cv.translate(float(c[0]),float(c[1]));cv.scale(1+sq*.55,1-sq*.6)
        cv.drawCircle(0,0,R,skia.Paint(Color=mixc(BALL,P_.DARK,.30),AntiAlias=True));cv.save();q=skia.PathBuilder() if False else None;cv.clipRRect(skia.RRect.MakeOval(skia.Rect.MakeLTRB(-R,-R,R,R)),True);cv.drawCircle(-R*.16,-R*.20,R*.96,skia.Paint(Color=BALL,AntiAlias=True));cv.drawCircle(-R*.34,-R*.42,R*.22,skia.Paint(Color=mixc(BALL,WH,.75),AntiAlias=True));cv.restore();cv.restore()
    for k in order:
        solid(cv,cam,blk[k]);solid(cv,cam,let[k])
        kk=KEY[k];hgt=(kk[2]+.12)-p[1]
        if abs(kk[1]-p[0])<.8 and abs(kk[3]-p[2])<.6 and hgt<2.2:   # soft contact shadow
            q=np.array([[p[0]+cos(a)*br*(1+.25*hgt),kk[2]+.115,p[2]+sin(a)*br*(1+.25*hgt)] for a in np.linspace(0,2*pi,18)[:-1]]);q[:,0]=np.clip(q[:,0],kk[1]-.5,kk[1]+.5);q[:,2]=np.clip(q[:,2],kk[3]-.5,kk[3]+.5);path(cv,[cam.p(cam.v(q))],skia.ColorSetA(P_.DARK,int(90*max(0,1-hgt/2.2))))
    dball()
def sub(b):return 7
if __name__=='__main__':main()
