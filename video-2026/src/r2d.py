import numpy as np,numba as nb,cv2,math,sys,subprocess,time
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from tl import *
OF=60;W,H=1080,1920
D=np.load('sim.npz');P,V,Rr,cls,wave,pop=[D[k] for k in('P','V','R','cls','wave','pop')];P=P.astype('f8');N=365
hx=lambda h:np.array([int(h[i:i+2],16) for i in(4,2,0)],'f4')/255   # BGR
AMB=hx('FF9716');COLS=[hx('2A3FD0'),hx('2B2C32'),hx('1FAE92'),hx('E3E7EF')];RED=hx('F01C38')
ss=lambda a,b,x:(lambda u:u*u*u*(u*(6*u-15)+10))(min(1,max(0,(x-a)/(b-a))))
def ball(t):
    f=min(t*FPS,NF-1e-6);i=int(f);u=f-i;return P[i]*(1-u)+P[i+1]*u,np.where((Rr[i]>0)&(Rr[i+1]>=0),Rr[i]*(1-u)+Rr[i+1]*u,0)
def cam(t):
    k=ss(21.7,24.2,t)-ss(26.9,28.7,t);rp=ball(min(t,27.3))[0][0]
    wide=np.array([1.1*math.sin(2*math.pi*t/DUR),-90+3*math.sin(math.pi*t/DUR)**2,9.]);aim=np.array([0,0,9.])
    cl=np.array([rp[0]-.6,-10.5,rp[2]+.8]);ca=np.array([rp[0],0,rp[2]+.35]);d=math.exp(math.log(90)*(1-k)+math.log(10.5)*k);u=(90-d)/79.5 if k>0 else 0
    pos=wide*(1-u)+cl*u;a=aim*(1-u)+ca*u;x=t-PHONE_IN-.17
    if x>0:e=.5*math.exp(-x*9);s=np.array([e*math.sin(x*70)*.5,0,e*math.cos(x*62)]);pos=pos+s;a=a+s
    return pos,a,k
def phone(t):
    if t<PHONE_IN or t>PHONE_OUT+.6:return None
    x=t-PHONE_IN
    if t>PHONE_OUT:u=(t-PHONE_OUT)/.45;return 0,12.1-2.2*math.sin(min(1,u*2)*math.pi)*(u<.5)+max(0,u-.25)**2*75,u*.3
    return 0,12.1+34*math.exp(-x*13)*math.cos(x*11)+.12*math.sin(t*3),.10*math.exp(-x*5)*math.sin(x*22)+.02*math.sin(t*1.7)
FL=4800.
def proj(p,c,a):
    d=p[...,1]-c[1];b=-c[1];return 540+FL*((p[...,0]-c[0])/d-(a[0]-c[0])/b),960-FL*((p[...,2]-c[2])/d-(a[2]-c[2])/b),FL/d
@nb.njit(parallel=True,fastmath=True,cache=True)
def bg(out,cx,cy,cz,ax,az,shB,shF,lit):
    H,W=out.shape[:2];FL=4800.
    A=np.array([.815,.915,.985],np.float32)
    for j in nb.prange(H):
        for i in range(W):
            tx=(i-540)/FL+(ax-cx)/(-cy);tz=-(j-960)/FL+(az-cz)/(-cy)
            xf=cx+tx*(-.58-cy);zf=cz+tz*(-.58-cy);xb=cx+tx*(.62-cy);zb=cz+tz*(.62-cy)
            # signed distance to niche opening (rounded lower corners)
            r=.35;qx=abs(xf)-9.05+r;qz=-(zf+.06)+r;sd=(math.sqrt(qx*qx+qz*qz) if qx>0 and qz>0 else max(qx,qz))-r
            aa=.5*(-cy)/FL+.004
            m=min(1.,max(0.,.5-sd/(2*aa)))
            fall=1.0-.0045*(xf+9)-.0045*max(0.,22-zf);front=min(1.0,max(.5,fall))
            if zf<0:front*=.90+.0*zf
            e=min(1.,max(0.,1-sd/.17));e*=e;rim=1+(.13 if zf<.3 else (-.10 if xf<0 else .05))*e
            f=front*rim*(1-.42*shF[j,i])
            b=0.
            if m>0:
                fb=1.0-.003*(xb+9)-.003*max(0.,20-zb)
                l=xb+9.02;s=1/(1+math.exp((l-.62)/.10));fb*=1-.50*s-.14*math.exp(-max(l,0)/.8)
                rr=9.02-xb;fb*=1-.16*math.exp(-max(rr,0)/.35);fb*=1-.22*math.exp(-max(zb,0)/.5)
                if zb<.0: # floor strip seen in close-up
                    fb*=1.0
                b=fb*(1-.46*shB[j,i])
            for k in range(3):out[j,i,k]=A[k]*(m*b*(1.0 if k==2 else (.995 if k==1 else .985))+(1-m)*f)
@nb.njit(fastmath=True,cache=True)
def balls(img,sx,sy,sr,c,occ,order,level,dim):
    H,W=img.shape[:2]
    for q in range(len(order)):
        n=order[q];R=sr[n]
        if R<.6:continue
        x0=max(0,int(sx[n]-R-1));x1=min(W,int(sx[n]+R+2));y0=max(0,int(sy[n]-R-1));y1=min(H,int(sy[n]+R+2))
        for j in range(y0,y1):
            for i in range(x0,x1):
                u=(i-sx[n])/R;v=(sy[n]-j)/R;r2=u*u+v*v;r=math.sqrt(r2)
                al=min(1.,max(0.,(1-r)*R+.5))
                if al<=0:continue
                if r2>.998:
                    s=math.sqrt(.998/r2);u*=s;v*=s;r2=.998
                w=math.sqrt(1-r2)
                # key light upper-left-front, soft wrap
                nl=-.46*u+.60*v+.655*w;dif=max(0.,(nl+.22)/1.22)
                oi=int(i+u*R*.95)>>2;oj=int(j-v*R*.95)>>2
                o=occ[min(max(oj,0),occ.shape[0]-1),min(max(oi,0),occ.shape[1]-1)]
                ao=1-.62*o*(1-w)**1.15
                sh=(.40+.80*dif)*ao
                boun=.20*max(0.,-v)*(1-o*.8)
                fr=(1-w)**4*.30
                # softbox reflections
                hx=-.46;hy=.0
                rx=2*w*u;ry=2*w*v
                a1=max(abs((rx+.62)*.95+(ry-.62)*.2),abs((ry-.70)*.95-(rx+.62)*.2));sp=1/(1+math.exp((a1-.17)/.022))
                a2=max(abs(rx-.80)*1.3,abs(ry+.02));sp2=.30/(1+math.exp((a2-.17)/.022))
                halo=.20*math.exp(-((rx+.62)**2+(ry-.70)**2)*2.2)
                for k in range(3):
                    cc=c[n,k];warm=(.90 if k==0 else (.97 if k==1 else 1.03))
                    if n==0 and level<.985:
                        # liquid in glass: surface ellipse seen slightly from above
                        ew=math.sqrt(max(1e-4,1-level*level));eh=.13*ew
                        dx=u/ew;dy=(v-level)/eh
                        if dx*dx+dy*dy<1:cc=min(1.,cc*1.05+(.10 if k==2 else .16));val=cc*(.92+.12*dy)
                        elif v>level:
                            g=(.80 if k==0 else (.88 if k==1 else .96));val=g*(.50+.38*w)*(1-.35*(1-w)**2)+cc*.10*(1-w)
                        else:val=cc*sh*warm+boun*cc*.9
                    else:val=cc*sh*warm+boun*cc*.9
                    val=val+(1-val)*min(1.,(sp*.92+sp2)*(1-.5*o*(1-w))+halo*.7+fr*(1-o))
                    img[j,i,k]=img[j,i,k]*(1-al)+val*al
fo=lambda s:ImageFont.truetype('../fonts/num.ttf',s)
_nc={}
def numimg(s):
    if s not in _nc:
        im=Image.new('L',(1100,420),0);ImageDraw.Draw(im).text((550,320),s,font=fo(330),fill=255,anchor='ms');_nc[s]=np.asarray(im).astype('f4')/255
    return _nc[s]
PX,PY=730,1480
feed=cv2.imread('feed.png').astype('f4')/255;fH=feed.shape[0]//5
feed=np.concatenate([feed,feed]) 
def rr(w,h,r):
    im=Image.new('L',(w*2,h*2),0);ImageDraw.Draw(im).rounded_rectangle((0,0,w*2-1,h*2-1),r*2,fill=255);return np.asarray(im.resize((w,h),Image.LANCZOS)).astype('f4')/255
body=rr(PX,PY,115);scr=np.zeros((PY,PX),'f4');scr[20:-20,20:-20]=rr(PX-40,PY-40,97)
def phonetex(t):
    z=(t-PHONE_IN)/.55;sw=math.floor(z);o=(sw+ss(0,.82,z-sw))%5;y=int(o*fH);s=cv2.resize(feed[y:y+fH],(PX-40,PY-40),interpolation=cv2.INTER_AREA)
    im=np.full((PY,PX,3),.045,'f4');yy=np.linspace(0,1,PY)[:,None];edge=body-cv2.erode(body,np.ones((7,7)));im+=edge[...,None]*.35
    full=np.zeros((PY,PX,3),'f4');full[20:-20,20:-20]=s*1.02;im=im*(1-scr[...,None])+full*scr[...,None]
    cv2.rectangle(im,(0,0),(0,0),0);cv2.ellipse(im,(PX//2,58),(52,15),0,0,360,(.02,.02,.02),-1,cv2.LINE_AA)
    return np.dstack([im,body])
def warp(tex,c,a,cx,cz,y,wu,rot):
    """texture whose width spans wu world units, centred at cx,cz"""
    h,w=tex.shape[:2];x,yy,s=proj(np.array([cx,y,cz]),c,a);k=s*wu/w;co,si=k*math.cos(rot),k*math.sin(rot)
    M=np.float32([[co,-si,x-co*w/2+si*h/2],[si,co,yy-si*w/2-co*h/2]]);return cv2.warpAffine(tex,M,(W,H),flags=cv2.INTER_AREA if k<1 else cv2.INTER_LINEAR)
def over(img,l,o=1):
    a=l[...,3:]*o;img*=1-a;img+=l[...,:3]*a
def discs(sx,sy,sr,idx,g=None):
    m=np.zeros((H//4,W//4),'f4')
    for n in idx:
        if sr[n]>.6 and -200<sy[n]<H+200:
            cv2.circle(m,(int(sx[n]*4),int(sy[n]*4)),max(1,int(sr[n]*4)),1.,-1,cv2.LINE_AA,4)
    return m
up=lambda m:cv2.resize(np.minimum(m,1).astype('f4'),(W,H),interpolation=cv2.INTER_CUBIC)
NT=[None]
def frame(t):
    c,a,k=cam(t);p,r=ball(t);sx,sy,s=proj(p,c,a);sr=r*s;u1=FL/-c[1]
    inn=np.where((pop>t)|(t>=RAMP0))[0];out=np.where((pop<=t)&(t<RAMP0)&(r>0))[0]
    # shadows
    q=p.copy();q[:,0]+=.42;q[:,2]-=.50;q[:,1]=.62;bx,by,bs=proj(q,c,a);shB=cv2.GaussianBlur(discs(bx,by,r*bs,inn),(0,0),max(.8,.16*u1/4))
    q=p.copy();dd=np.maximum(0,-.58-p[:,1]);q[:,0]+=.5*dd;q[:,2]-=.62*dd;q[:,1]=-.58;bx,by,bs=proj(q,c,a)
    near=out[dd[out]<4];far=out[(dd[out]>=4)&(dd[out]<16)]
    o1=cv2.GaussianBlur(discs(bx,by,r*bs,near),(0,0),max(1,.3*u1/4))*.8+cv2.GaussianBlur(discs(bx,by,r*bs*1.25,far),(0,0),max(1,.8*u1/4))*.4
    ph=phone(t)
    if ph:
        s1=np.dstack([body]*4)[::4,::4];w=warp(s1,c,a,ph[0]+1.8,ph[1]-2.3,.0,7.3,ph[2])[::4,::4,0];w=cv2.GaussianBlur(w,(0,0),.75*u1/4);shB=np.maximum(shB,w*.85);o1=np.maximum(o1,w*.7)
    img=np.empty((H,W,3),'f4');bg(img,c[0],c[1],c[2],a[0],a[2],up(shB),up(o1),0.)
    # number
    if 2.6<=t<=32.2 and k<.9:
        a2=t<28.35;tx=str(int((pop>(NT[0] or t)).sum())) if a2 else '2027';x=t-(2.6 if a2 else 28.35);e=1-math.exp(-x*9)*math.cos(x*14)
        if t>31.8:e=1-ss(31.8,32.2,t)
        if 28.1<t<28.35:e=1-ss(28.1,28.34,t)
        if e>.02:
            m=numimg(tx);z=22.4 if a2 else 15.9;sh=warp(np.dstack([m*0]*3+[m]),c,a,.16,z-.18,.6,15*e,0);sh=cv2.GaussianBlur(sh,(0,0),5);over(img,sh,.38)
            col=np.array([.105,.135,.165],'f4');hi=warp(np.dstack([m*.32,m*.40,m*.47,m]),c,a,-.035,z+.04,.6,15*e,0);over(img,hi)
            over(img,warp(np.dstack([np.full_like(m,v) for v in col]+[m]),c,a,0,z,.6,15*e,0))
    # colours
    C=np.tile(AMB,(N,1))
    if t<RAMP0:
        for j in range(4):
            m=cls==j;u=np.clip((t-wave[m])/.22,0,1)[:,None];C[m]=AMB*(1-u)+COLS[j]*u
    C[0]=RED
    for t0,A in((2.95,.55),(4.05,.8),(4.95,.45),(14.0,.55),(14.95,.85),(15.9,.45)):
        x=t-t0
        if 0<x<2.2:
            dd=np.hypot(p[:,0]-p[0,0],p[:,2]-p[0,2]);g=A*np.exp(-((dd-15*x)/1.5)**2)*(1-x/2.2);g[0]=max(g[0],A*.6*math.exp(-x*5));C=C+(np.array([.62,.90,1.])-C)*g[:,None]
    occ=cv2.GaussianBlur(discs(sx,sy,sr,inn),(0,0),max(.8,.10*u1/4))
    lv=1-(1-.4815)*ss(24.0,25.5,t) if t<27.5 else 1.
    f=lambda idx:balls(img,sx,sy,sr,C.astype('f4'),occ.astype('f4'),idx,lv,0.)
    f(inn);zero=out[cls[out]!=3];f(zero[np.argsort(-p[zero,1])])
    if ph:
        over(img,warp(phonetex(t),c,a,ph[0],ph[1],-3.4,7.3,ph[2]));gl=cv2.GaussianBlur(cv2.resize(img,(W//8,H//8)),(0,0),16);
    sw=out[cls[out]==3];occ[:]=0;f(sw[np.argsort(-p[sw,1])])
    return img
def speed(t):
    p,r=ball(t);p2,_=ball(min(t+1/OF,DUR-1e-4));c,a,_=cam(t);c2,a2,_=cam(min(t+1/OF,DUR-1e-4));x,y,s=proj(p,c,a);x2,y2,_=proj(p2,c2,a2);v=(r>0)&(y>-60)&(y<H+60)
    m=np.hypot(x2-x,y2-y)[v].max() if v.any() else 0
    if phone(t) and (t<PHONE_IN+.4 or t>PHONE_OUT):m=max(m,60)
    return m
def shot(n):
    t=n/OF;m=speed(t);NT[0]=t;S=1 if m<1.5 else (4 if m<8 else 8)
    return sum(frame(min(t+(i/S)*.55/OF,DUR-1e-4)) for i in range(S))/S
