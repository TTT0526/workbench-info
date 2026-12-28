# NEVER LOOK BACK - one rider, one line of action. python3 ride.py out [t1+t2..]
import cv2,numpy as np,functools,math,os,sys
from multiprocessing import Pool
from PIL import Image,ImageDraw,ImageFont
W,H,FPS=1080,1920,60;b=60/72.5;D=3*b
T=dict(grip=D,dash=D+b,tilt=D+2*b,helm=D+2.5*b,red=D+3*b,wide=D+3.5*b,throt=D+4.5*b,rear=D+5*b,hush=D+6*b,end=D+6.5*b)
TOTAL=int(round((T['end']+.35)*FPS))
@functools.lru_cache(10)
def rd(d,i):return cv2.imread(f'r/{d}/{i:03d}.jpg')
ip=lambda x,K:[float(np.interp(x,[k[0] for k in K],[k[j] for k in K])) for j in range(1,len(K[0]))]
eo=lambda x:1-(1-min(max(x,0),1))**3
ei=lambda x:min(max(x,0),1)**3
# each shot: start, end, plate, frame(u), anchor track (frame,x,y), screen pos of anchor, scale(u), entry kick, exit kick
def smooth(x):x=min(max(x,0),1);return x*x*(3-2*x)
S=[
 dict(n='stand',a=0,f=lambda u:3+u*23,k=[(3,2560,820),(30,2560,840),(55,2560,860),(63,2560,870)],p=lambda u:(560,1010-20*u),s=lambda u:1.0+.05*u,out=(.20,.55,(2330,1420))),
 dict(n='grip',a=T['grip'],f=lambda u:62+u*30,k=[(56,3000,900),(64,2960,1000),(76,2780,1420),(99,2720,1580)],p=lambda u:(540,1060),s=lambda u:1.02+.10*u,inn=(.22,.24),out=(.14,.30,None)),
 dict(n='dash',a=T['dash'],f=lambda u:84+u*30,k=[(78,2080,740),(84,2080,750),(104,1590,580),(113,1590,580)],p=lambda u:(540,840),s=lambda u:1.20+.12*u,inn=(.20,.22),out=(.14,.30,None)),
 dict(n='tilt',a=T['tilt'],f=lambda u:148+u*36,k=[(144,1000,1500),(150,960,1450),(163,1200,1330)],p=lambda u:(540,1060+400*ei((u-.12)/(b/2-.12))),s=lambda u:1.12,inn=(.16,.20)),
 dict(n='helm',a=T['helm'],f=lambda u:52+u*24,k=[(44,1640,1130),(60,1640,1130),(77,1640,1130)],p=lambda u:(540,900-240*(1-eo(u/.24))),s=lambda u:.99+.04*u,inn=(.24,-.28)),
 dict(n='red',a=T['red'],f=lambda u:130+u*24,k=[(116,1480,700),(136,1540,960),(155,1500,900)],p=lambda u:(540,900),s=lambda u:1.0+.05*u),
 dict(n='wide',a=T['wide'],f=lambda u:36+u*24,k=[(30,1340,640),(40,1330,670),(60,1330,670),(79,1330,670)],p=lambda u:(540-150*smooth(u/.75),900-275*smooth(u/.75)),s=lambda u:1.60-.66*smooth(u/.75)),
 dict(n='throt',a=T['throt'],f=lambda u:62+u*26,k=[(56,1250,1500),(70,1250,1500),(84,1250,1560)],p=lambda u:(540,1060),s=lambda u:1.25+.12*u,inn=(.16,.22),out=(.14,.40,None)),
 dict(n='burst',a=T['rear'],f=lambda u:42+(u*24 if u<b else b*24+(u-b)*14),k=[(34,1720,900),(60,1690,900),(89,1690,900)],p=lambda u:(540,900),s=lambda u:.90+.10*u,inn=(.22,.0)),
]
for i,s in enumerate(S):s['z']=S[i+1]['a'] if i+1<len(S) else T['end']
LUT={}
def grade(x,n):
    x=x.astype(np.float32)/255
    if n in('stand','grip','dash','tilt','helm'):
        l=x@np.array([.25,.55,.20],np.float32);x=x*.80+l[...,None]*.20;x=np.clip(x*(1.12 if n not in('tilt',) else 1.35),0,1)
    elif n=='burst':x=np.clip(x*.93,0,1)
    else:x=np.clip(x*1.22,0,1)**.95
    return np.clip(x+.10*(x-.4)*(1-abs(2*x-1)),0,1)
def geo(s,t):
    u=t-s['a'];fr=min(max(s['f'](u),s['k'][0][0]),s['k'][-1][0]);ax,ay=ip(fr,s['k']);px,py=s['p'](u);z=s['s'](u)
    if 'inn' in s:d,g=s['inn'];z*=math.exp(-g*(1-eo(u/d)))
    if 'out' in s:
        d,g,tg=s['out'];e=ei((t-(s['z']-d))/d);z*=math.exp(g*e)
        if tg:ax+=(tg[0]-ax)*e;ay+=(tg[1]-ay)*e
    z=max(z,.8895);tx,ty=px-ax*z,py-ay*z           # never show the plate edge
    tx=min(0,max(W-3840*z,tx));ty=ty if s.get('free') else min(0,max(H-2160*z,ty));return int(fr),z,tx,ty
font=ImageFont.truetype('anton.ttf',900)
@functools.lru_cache(8)
def word(w):
    l,t,r,q=font.getbbox(w);im=Image.new('L',(r-l,q-t),0);ImageDraw.Draw(im).text((-l,-t),w,255,font=font);m=np.zeros((H,W),np.uint8);m[150:810,50:1030]=cv2.resize(np.array(im),(980,660),interpolation=cv2.INTER_AREA);return m
@functools.lru_cache(4)
def matte(i):
    m=cv2.imread(f'pl/stand_m/{i:03d}.png',0);n=[cv2.imread(f'pl/stand_m/{min(max(i+d,0),63):03d}.png',0) for d in(-1,1)];m=np.median(np.stack([m]+n),0).astype(np.uint8);m=cv2.resize(m,(1920,1080),interpolation=cv2.INTER_CUBIC);return cv2.GaussianBlur(m,(0,0),1)
def layer(s,t):
    f,z,tx,ty=geo(s,t);M=np.float32([[z,0,tx],[0,z,ty]]);x=grade(cv2.warpAffine(rd(s['n'],f),M,(W,H),flags=cv2.INTER_CUBIC if z>1 else cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE),s['n'])
    if s['n']=='stand':
        m=cv2.warpAffine(matte(f),np.float32([[z*2,0,tx],[0,z*2,ty]]),(W,H),flags=cv2.INTER_CUBIC).astype(np.float32)/255;m=np.clip((m-.12)/.76,0,1)
        k=min(int(t/b),2);v=t-k*b;g=1.07-.07*eo(v/.22);q=cv2.warpAffine(word(('NEVER','LOOK','BACK')[k]),np.float32([[g,0,540*(1-g)],[0,g,480*(1-g)]]),(W,H)).astype(np.float32)/255
        e=ei((t-(D-.2))/.2);q*=1-e
        c=(m>.97).astype(np.float32);c=cv2.erode(c,np.ones((9,9)));S4=(W//2,H//2);w_=cv2.GaussianBlur(cv2.resize(c,S4),(0,0),7);cl=cv2.GaussianBlur(cv2.resize(x*c[...,None],S4),(0,0),7)/(w_[...,None]+1e-3);cl=cv2.resize(cl,(W,H))
        fg=x*c[...,None]+np.minimum(cl,x)*(1-c[...,None])   # edge pixels borrow colour from inside her: no blue rim
        bg=x*(.62+.38*e);gl=cv2.resize(cv2.GaussianBlur(cv2.resize(q,(W//8,H//8)),(0,0),12),(W,H));bg=bg*(1-q[...,None])+np.array([.93,.97,1.],np.float32)*q[...,None]+gl[...,None]*np.array([.30,.16,.04],np.float32)*(1-q[...,None])
        mk=(m*q)[...,None];x=np.where(q[...,None]>.01,bg*(1-m[...,None])+fg*m[...,None],bg*(1-m[...,None])+x*m[...,None])
    return x
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);VG=(1-.30*np.clip(((xx/W-.5)**2*1.5+(yy/H-.5)**2*1.5),0,1))[...,None]
def frame(t):
    if t>=T['end']-1e-6:return np.zeros((H,W,3),np.uint8)
    s=[q for q in S if q['a']<=t+1e-6][-1]
    g0,g1=geo(s,t),geo(s,min(t+1/FPS/2,s['z']-1e-4));cx=540;mv=abs(g1[1]/g0[1]-1)*960+math.hypot((g1[2]-g0[2])+cx*0,(g1[3]-g0[3]))*.2
    n=1 if mv<5 else 4 if mv<14 else 9;x=sum(layer(s,min(t+j/n/FPS*.6,s['z']-1e-4)) for j in range(n))/n
    h=t-T['red'];x=x*(1+.35*math.exp(-h/.10)) if h>=0 and h<.5 else x
    x=x*VG;rng=np.random.default_rng(int(t*24));x=x+cv2.resize(rng.normal(0,.012,(H//2,W//2)).astype(np.float32),(W,H))[...,None]
    return (np.clip(x,0,1)*255+.5).astype(np.uint8)
def job(a):
    o,i,t=a;cv2.imwrite(f'{o}/{i:04d}.jpg',frame(t),[1,96])
if __name__=='__main__':
    cv2.setNumThreads(1);o=sys.argv[1];os.makedirs(o,exist_ok=True)
    L=[(o,i,i/FPS) for i in range(TOTAL)] if len(sys.argv)<3 else [(o,round(float(k)*1000),float(k)) for k in sys.argv[2].split('+')]
    with Pool(4) as p:p.map(job,L,chunksize=6 if len(L)>40 else 1)
    print(TOTAL,{k:round(v,2) for k,v in T.items()})
