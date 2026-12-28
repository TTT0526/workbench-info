# BE THE FIRE - cut on the kicks, time stops in the gaps. python3 fire.py outdir [beat+beat..]
import cv2,numpy as np,math,functools,os,sys
from multiprocessing import Pool
from PIL import Image,ImageDraw,ImageFont
W,H,FULL,FPS=1080,810,1920,60;B=.48;I=8*B;END=38;TOTAL=int(round((I+(END+1.2)*B)*FPS))
RG={k:(int(sorted(os.listdir('pl/'+k))[0][:3]),int(sorted(os.listdir('pl/'+k))[-1][:3])) for k in os.listdir('pl') if len(k)<5 and k!='i'}
@functools.lru_cache(40)
def rd(k,i):
    a,b=RG[k];return cv2.imread(f'pl/{k}/{min(max(i,a),b):03d}.jpg')
def src(k,f):
    i=int(math.floor(f));w=f-i
    return rd(k,i).astype(np.float32)/255 if w<.12 else rd(k,i+1).astype(np.float32)/255 if w>.88 else cv2.addWeighted(rd(k,i),1-w,rd(k,i+1),w,0).astype(np.float32)/255
def view(x,cx,cy,z,w,h,bl=0):
    z=max(z,h/x.shape[0]+1e-4,w/x.shape[1]+1e-4)
    def one(z):
        tx=min(0,max(w-x.shape[1]*z,w/2-cx*z));ty=min(0,max(h-x.shape[0]*z,h/2-cy*z));return cv2.warpAffine(x,np.float32([[z,0,tx],[0,z,ty]]),(w,h),flags=cv2.INTER_AREA if z<.5 else cv2.INTER_LINEAR)
    if z<.5:
        s=.5;x=cv2.resize(x,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);cx*=s;cy*=s;z/=s
    return one(z) if bl<.004 else sum(one(z*(1+bl*j/4)) for j in range(5))/5
# start,end beats, plate, f0,f1, freeze beat, centre x, centre y, zoom
S=[(-8,-4,'i1',0,47,None,1010,540,.75),(-4,-.5,'i2',188,232,None,1170,560,.92),(0,4,'a',38,112,3,1000,540,.80),(4,7,'b',64,123,None,930,540,.76),(7,11,'k',368,430,10,1000,540,.77),(11,13,'d',12,56,None,960,540,.76),
 (13,16,'e',34,101,None,980,540,.76),(16,20,'g',324,357,19,1000,560,.80),(20,23,'TRI',0,0,None,0,0,0),(23,27,'GRID',0,0,26,0,0,0),(27,29,'l',459,512,None,980,550,.80),(29,30.75,'n',454,507,None,900,540,.77),
 (31.1,33,'face',190,212,None,1000,540,.76),(33,35,'o',202,244,34,960,540,.78),(35,38,'p',122,178,None,960,540,.76)]
def fr(s,t):
    a,b,k,f0,f1,fz=s[:6];e=fz if fz else b;u=min(max((t-a)/(e-a),0),1);u=u if a<0 or k=='face' else 1-(1-u)**1.45;return f0+(f1-f0)*u
font=ImageFont.truetype('../anton.ttf',700)
@functools.lru_cache(12)
def word(w,x0,y0,h):
    l,t,r,q=font.getbbox(w);im=Image.new('L',(r-l,q-t),0);ImageDraw.Draw(im).text((-l,-t),w,255,font=font);ww=int((r-l)*h/(q-t)*1.08);m=np.zeros((H,W),np.float32);x=x0-ww//2;m[y0:y0+h,x:x+ww]=cv2.resize(np.array(im),(ww,h),interpolation=cv2.INTER_AREA)/255.;return m
def mt(k,f):
    a,b=RG[k];i=min(max(int(round(f)),a),b);m=[cv2.imread(f'../pl/{k}_m/{min(max(j,a),b):03d}.png',0) for j in(i-1,i,i+1)];return cv2.resize(np.median(np.stack(m),0).astype(np.float32)/255,(1920,1080),interpolation=cv2.INTER_CUBIC)
TX=[(-8,-6,"DON'T"),(-6,-4,'PLAY'),(-4,-2,'WITH'),(-2,-.5,'FIRE'),(31.1,32,'BE'),(32,33,'THE'),(33,35,'FIRE')]
NO=0 and cv2.resize(np.random.default_rng(3).random((27,36)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*.6+cv2.resize(np.random.default_rng(4).random((108,144)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*.4
rg=np.random.default_rng(9);EM=rg.random((150,6))
def embers(x,t,amt):
    if amt<=0:return x
    L=np.zeros((H//2,W//2,3),np.float32);s=t*B
    for p in EM[:int(150*min(amt,1))]:
        life=1.2+1.6*p[2];q=((s/life+p[3])%1);px=(p[0]+.05*math.sin(s*3*p[4]+9*p[5]))*W/2;py=(1.05-q*(.5+.7*p[1]))*H/2;a=math.sin(math.pi*q)*(.35+.65*p[5]);cv2.circle(L,(int(px*8),int(py*8)),int((.5+1.0*p[4])*8),(.12*a,.45*a,1.0*a),-1,cv2.LINE_AA,3)
    L=cv2.GaussianBlur(L,(0,0),.7)+cv2.GaussianBlur(L,(0,0),4)*1.2;return x+cv2.resize(L,(W,H))*min(amt,1)
TRI=[('h',276,299,960),('g',362,418,1010),('c',262,318,680)];GR=[('a',10,1000),('b',70,930),('c',268,850),('k',385,1000),('d',20,960),('e',30,980),('g',330,1000),('o',208,960),('p',130,960)]
def shot(s,t):
    a,b,k,f0,f1,fz,cx,cy,z=s;h=t-a;slam=math.exp(-h*B/.09) if a>=0 and k!='face' else 0
    if k=='TRI':
        o=np.zeros((H,W,3),np.float32)
        for j,(p,g0,g1,c) in enumerate(TRI):
            v=t-20-j
            if v<0:continue
            u=min(v/(3-j)*1.0,1);x=src(p,g0+(g1-g0)*(1-(1-u)**1.3)*(1-.22*j));sl=math.exp(-v*B/.08);y=view(x,c,540,.76*(1+.10*sl),354,H,.05*sl);dy=int(-H*.16*sl);y=np.roll(y,dy,0)*(1+.5*sl);o[:,j*363:j*363+354]=y
        return o
    if k=='GRID':
        o=np.zeros((H,W,3),np.float32);tt=min(t,26)
        for j,(p,g0,c) in enumerate(GR):
            v=t-23-[4,0,8,2,6,1,7,3,5].index(j)*.25
            if v<0:continue
            sl=math.exp(-v*B/.07);x=src(p,min(g0+max(0,tt-23)*B*24*1.35,RG[p][1]));y=view(x,c,540,.25*(1+.18*sl),354,264);r,q=divmod(j,3);o[r*273:r*273+264,q*363:q*363+354]=y*(1+.6*sl)
        if t>=26:o=o*(1-.35*min((t-26)*4,1));
        return o
    f=fr(s,t);x=src(k,f);zz=z*(1+.020*h/(b-a)*2)*(1+.11*slam);bl=.07*slam
    if fz and t>=fz:zz*=1+.05*(t-fz)
    y=view(x,cx,cy,zz,W,H,bl)
    for ta,tb,w in TX:
        if ta<=t<tb:
            v=(t-ta)*B;m=view(mt(k,f),cx,cy,zz,W,H);m=np.clip((m-.15)/.7,0,1);g=1+.10*math.exp(-v/.07);wd=word(w,540,*((36,172) if k=='face' else (48,250)));wd=cv2.warpAffine(wd,np.float32([[g,0,540*(1-g)],[0,g,173*(1-g)]]),(W,H))
            fire=np.clip((y[...,2]-y[...,0]-.25)/.35,0,1)*np.clip((y[...,2]-.45)/.3,0,1);q=(wd*(1-m)*(1-fire*.92))[...,None];col=np.array([.80,.90,.96],np.float32);y=y*(1-q)+col*q
    if fz and t>=fz:                                          # time stop: colder, darker, only embers move
        e=min((t-fz)*5,1);l=y.mean(2,keepdims=True);y=y*(1-.12*e)+(l-y)*.10*e
    if a>=0 and k!='face':y=y*(1+.10*math.exp(-h*B/.06))
    return y
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);VG=(1-.34*np.clip((xx/W-.5)**2*1.6+(yy/H-.5)**2*1.6,0,1))[...,None]
def frame(t):                                                  # t in beats from the drop
    o=np.zeros((FULL,W,3),np.uint8);c=[s for s in S if s[0]<=t<s[1]]
    if not c or t>=END:return o
    s=c[0];x=shot(s,t);j=S.index(s)
    x=embers(x,t,.35 if t<0 else .9 if s[5] and t>=s[5] else .55 if s[2] not in('TRI','GRID') else 0);x=x*(VG if s[2] not in('TRI','GRID') else 1)
    if t<-7.75:x=x*min(1,.35+(t+8)/.25*.65)
    lum=cv2.GaussianBlur(cv2.resize(x.mean(2),(W//6,H//6),interpolation=cv2.INTER_AREA),(0,0),14);x=x/(1+1.1*np.clip(cv2.resize(lum,(W,H))-.30,0,1))[...,None]
    x=np.clip(x,0,None);x=x*1.04-.012;x=np.where(x>.82,.82+.18*np.tanh((x-.82)/.18),x);x=x+cv2.resize(np.random.default_rng(int((t+9)*20)).normal(0,.010,(H//2,W//2)).astype(np.float32),(W,H))[...,None]
    p=(FULL-H)//2;o[p:p+H]=(np.clip(x,0,1)*255+.5).astype(np.uint8);return o
def job(a):
    try:cv2.imwrite(f'{a[0]}/{a[1]:05d}.jpg',frame(a[2]),[1,96])
    except Exception as e:print('ERR',a,repr(e));raise
if __name__=='__main__':
    cv2.setNumThreads(1);o=sys.argv[1];os.makedirs(o,exist_ok=True)
    if len(sys.argv)>2 and '+' in sys.argv[2]:L=[(o,round((float(k)+9)*100),float(k)) for k in sys.argv[2].split('+')]
    else:
        a,b=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (0,TOTAL);L=[(o,i,(i/FPS-I)/B+1e-6) for i in range(a,min(b,TOTAL))]
    with Pool(4) as p:p.map(job,L,chunksize=5 if len(L)>60 else 1)
    print('ok',len(L),TOTAL,TOTAL/FPS)
