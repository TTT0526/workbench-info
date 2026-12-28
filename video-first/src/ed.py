import cv2,numpy as np,sys,os,math,functools
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1);W,H,FPS=1080,1920,60;b=.8275;D=3*b
T=dict(red=D,scope=D+b/2,eye=D+1.5*b,lens=D+2.5*b,fire=D+3*b,tri=D+3.5*b,nt=D+4*b,you=D+4.5*b,hush=D+5*b,end=D+5.5*b);TOTAL=round((T['end']+.35)*FPS)
RED=np.array([.10,.055,.80],np.float32);BONE=np.array([.80,.88,.93],np.float32);INK=np.array([.022,.018,.03],np.float32)
eo=lambda u:1-(1-min(1,max(0,u)))**4
eio=lambda u:(lambda x:x*x*x*(x*(6*x-15)+10))(min(1,max(0,u)))
@functools.lru_cache(10)
def rd(n,i):
    F=sorted(os.listdir('pl/'+n));x=cv2.imread(f'pl/{n}/{F[min(max(i,0),len(F)-1)]}',cv2.IMREAD_UNCHANGED);return x.astype(np.float32)/255
@functools.lru_cache(10)
def matte(n,i):
    m=cv2.imread('pl/%s_r/%03d.png'%(n,i+1),0).astype(np.float32)/255
    return m
def place(x,sc,ax,ay,px,py,border=cv2.BORDER_CONSTANT):   # source point (ax,ay in 0..1) lands on canvas px,py at scale sc
    h,w=x.shape[:2];M=np.array([[sc,0,px-ax*w*sc],[0,sc,py-ay*h*sc]],np.float32);return cv2.warpAffine(x,M,(W,H),flags=cv2.INTER_CUBIC if sc>1 else cv2.INTER_LINEAR,borderMode=border)
@functools.lru_cache(16)
def word(s,w,h):          # a word stretched to an exact block
    f=ImageFont.truetype('anton.ttf',500);bb=f.getbbox(s);im=Image.new('L',(bb[2]-bb[0],bb[3]-bb[1]));ImageDraw.Draw(im).text((-bb[0],-bb[1]),s,font=f,fill=255);return np.array(im.resize((w,h),Image.LANCZOS)).astype(np.float32)/255
def tx(s,x,y,w,h,z=1):
    a=word(s,w,h);M=np.array([[z,0,x+w/2-w/2*z],[0,z,y+h/2-h/2*z]],np.float32);return cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR)[...,None]
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);VG=1-.30*np.clip(((xx-540)/950)**2+((yy-900)/1450)**2,0,1.3)[...,None]
def circ(cx,cy,r,s=2.):return np.clip((r-np.hypot(xx-cx,yy-cy))/s+.5,0,1)[...,None]
def cur(o,g=1,c=.5,sat=1):
    l=(o@np.array([.114,.587,.299],np.float32))[...,None];o=np.clip((l+(o-l)*sat)*g,0,1);return o*(1-c)+c*o*o*(3-2*o)
def torch(i):
    x=cv2.GaussianBlur(cv2.resize(rd('det',i),(341,192),interpolation=cv2.INTER_AREA).max(2),(0,0),2);_,_,_,p=cv2.minMaxLoc(x);return p[0]/341,p[1]/192
@functools.lru_cache(1)
def path():
    P=np.array([torch(i) for i in range(10,80)]);k=np.ones(7)/7;return np.stack([np.convolve(np.pad(P[:,c],3,'edge'),k,'valid') for c in(0,1)],1)
@functools.lru_cache(1)
def HP():
    r=[]
    for i in range(54):
        q=np.where(rd('aim_m',i)[:170].max(0)>.5)[0];r.append((q[0]+q[-1])/2/1280 if len(q) else .5)
    k=np.ones(9)/9;return np.convolve(np.pad(r,4,'edge'),k,'valid')
def HX(i):return HP()[min(i,53)]
def tone(a,g=2.25,p=.80):      # lift by luminance so whites keep one colour, roll off the rim light
    l=(a@np.array([.114,.587,.299],np.float32))[...,None]+1e-4;n=np.clip(l*g,0,4)**p;n=n/(1+.42*n**2);c=np.clip(a/l,.6,1.5);return np.clip(n*(1+(c-1)*.7),0,1)
LOW=np.clip((1640-np.mgrid[0:H,0:1])/430.,0,1).astype(np.float32)[0][...,None] if 0 else np.clip((1660-np.arange(H,dtype=np.float32))/480,0,1)[:,None,None]
def comp(bg,a,m,wrap=.0):
    a=a*(LOW**1.5)
    if wrap:
        s=cv2.resize(cv2.GaussianBlur(cv2.resize(m,(W//4,H//4)),(0,0),5),(W,H))[...,None];e=np.clip((1-s)*2,0,1);B=cv2.resize(cv2.GaussianBlur(cv2.resize(bg,(W//8,H//8),interpolation=cv2.INTER_AREA),(0,0),14),(W,H));a=a*(1-.40*e)+B*e*wrap*.8
    return bg*(1-m)+a*m
def shot(t):
    if t<T['scope']:     # the detective, cut out, type behind him
        i=int(27+min(t,D)*16.8);tc=path()[min(max(i-10,0),69)];hx=.615+(tc[0]-.69)*.55;sc=.80+.05*eio(t/D)
        if t>=D:sc*=1.10-.04*eo((t-D)/.35)
        px,py=560,1960;a=place(rd('det',i),sc,hx,1,px,py);m=place(matte('det',i),sc,hx,1,px,py)[...,None]
        lx=px+(tc[0]-hx)*3413*sc;ly=py+(tc[1]-1)*1920*sc
        a=tone(a)
        if t<D:
            k=int(t/b);u=(t-k*b);bg=np.ones((H,W,3),np.float32)*INK;s=('WHO','SHOOTS','FIRST?')[k];q=tx(s,50,150,980,760,1.10-.10*eo(u/.30));bg=bg*(1-q)+BONE*q*(.55+.45*min(1,u/.07));o=comp(bg,a,m,.10);g=np.exp(-((xx-lx)**2+(yy-ly)**2)/(2*150**2))[...,None];o=1-(1-o)*(1-g*.42*np.array([.8,.95,1],np.float32))
        else:
            u=t-D;bg=np.ones((H,W,3),np.float32)*RED
            for s,y,h in(('WHO',70,560),('SHOOTS',670,560),('FIRST?',1270,560)):q=tx(s,45,y,990,h,1.06-.06*eo(u/.25));bg=bg*(1-q)+INK*q
            o=comp(bg,cur(a,1.05,.6,.8),m,.22)
            if u<.034:o=o*.35+.65*np.array([.80,.90,1.],np.float32)
        z=t-(T['scope']-.16)
        if z>0:                       # dive through the torch into the rifle scope
            e=(z/.16)**2.2;s=1+e*3.2;M=np.array([[s,0,lx-(lx+(540-lx)*e)*0-lx*s+(540-lx)*e],[0,s,-ly*s+ly+(880-ly)*e]],np.float32);o=cv2.warpAffine(o,M,(W,H),borderMode=cv2.BORDER_REPLICATE);cx,cy=lx+(540-lx)*e,ly+(880-ly)*e;r=60+e*900;c=circ(cx,cy,r,6);o=o*(1-c)+scope(T['scope'],e)*c
        return o
    if t<T['eye']:
        o=scope(t,1);z=t-(T['eye']-.13)
        return o
    if t<T['lens']:
        u=t-T['eye'];e=eio(u/.40);x=rd('eye',int(6+u*24));lens=(.578,.262);s=5.2*(1-e)+1.27*e;s=math.exp(math.log(5.2)*(1-e)+math.log(1.27)*e);ax=lens[0]*(1-e)+.335*e;ay=lens[1]*(1-e)+.50*e;s*=1+.05*max(0,u-.4);o=cur(place(x,s,ax,ay,540,880*(1-e)+900*e,cv2.BORDER_REPLICATE),1.1,.6,1.05)
        r=(.050*3840*s)*.80;c=circ(540+(lens[0]-ax)*3840*s,880*(1-e)+900*e+(lens[1]-ay)*1714*s,r,3)
        if u<.36:q=1-eo((u-.16)/.2);o=o*(1-c*q)+scope(t,1,max(.03,r/760))*c*q
        return o
    if t<T['fire']:
        u=t-T['lens'];s=1.42-.18*eo(u/.25)+.03*u;return cur(place(rd('lens',int(13+u*24)),s,.525,.50,540,860,cv2.BORDER_REPLICATE),1.0,.75,1.0)
    if t<T['tri']:
        u=t-T['fire'];x=rd('fire',int(214+u*26));s=2.05+.12*u-.18*(1-eo(u/.25))*-1;return cur(place(x,s,.50,.50,540,960,cv2.BORDER_REPLICATE),1.35,.4,1.05)
    if t<T['nt']:         # three stares stacked, each slams in on a sixteenth
        u=t-T['tri'];o=shot(T['tri']-.001)*.55;P=[('eye',18,.335,.40,1.25,1.1),('lens',22,.525,.52,1.15,1.),('face',88,.62,.33,1.15,2.2)]
        for k,(n,i,ax,ay,s,g) in enumerate(P):
            v=u-k*b/8
            if v<0:continue
            y0=k*640;q=place(rd(n,i+int(u*24)),s*(1.12-.12*eo(v/.2)),ax,ay,540,y0+320,cv2.BORDER_REPLICATE);d=int((1-eo(v/.12))*W)*(1 if k%2==0 else -1);q=cur(q,g,.6);sl=np.zeros((640,W,3),np.float32)+INK
            if d>=0:sl[:,d:]=q[y0:y0+640,:W-d]
            else:sl[:,:d]=q[y0:y0+640,-d:]
            o[y0+5:y0+635]=sl[5:635]
        return o
    if t<T['end']:         # punchline behind the hat
        u=t-T['nt'];i=int(4+min(u,T['hush']-T['nt'])*24+max(0,t-T['hush'])*10);sc=.86+.06*u;hx=HX(i);P=(sc,hx,1,560,1990);a=place(rd('aim',i),*P);m=place(matte('aim',i),*P)[...,None];f=cur(tone(a),1.05,.5,.8)
        k=t>=T['you'];v=t-(T['you'] if k else T['nt']);q=tx('YOU.' if k else 'NOT',50,130,980,800,1.10-.10*eo(v/.25));bg=np.ones((H,W,3),np.float32)*(RED if k else INK);bg=bg*(1-q)+(INK if k else BONE)*q;return comp(bg,f,m,.22 if k else .10)
    return np.zeros((H,W,3),np.float32)
def scope(t,e,z=1):
    u=t-T['scope'];s=1.20+.05*u;h=t-(T['scope']+b/2)
    if h>0:s*=1+.10*math.exp(-h*9)
    x=place(rd('scope',int(34+max(0,u)*24)),s*max(z,.02),.505,.50,540,880,cv2.BORDER_REPLICATE);return cur(x,1.18,.6,1.1)*(1-.0*e)
KICK=[(D,1.),(T['scope']+b/2,.7),(T['eye'],.4),(T['lens'],.6),(T['fire'],.5),(T['nt'],.7),(T['you'],1.)]
def frame(i):
    t=i/FPS+1e-5
    if t>=T['end']:return np.zeros((H,W,3),np.uint8)
    o=shot(t);dx=dy=0;z=1
    for a,w in KICK:
        h=t-a
        if 0<=h<.35:e=w*math.exp(-h*13);dy+=16*e*math.sin(h*46+1.2);dx+=7*e*math.sin(h*38);z+=.018*e
    if z>1.0005:o=cv2.warpAffine(o,np.array([[z,0,540-540*z+dx],[0,z,960-960*z+dy]],np.float32),(W,H),borderMode=cv2.BORDER_REPLICATE)
    bl=cv2.GaussianBlur(cv2.resize(np.maximum(o-.62,0),(W//6,H//6),interpolation=cv2.INTER_AREA),(0,0),9);o=1-(1-np.clip(o,0,1))*(1-np.clip(cv2.resize(bl,(W,H))*.55,0,1));o*=VG
    n=cv2.resize(np.random.default_rng(i//2).normal(0,.014,(H//2,W//2)).astype(np.float32),(W,H))[...,None];return np.clip((o+n)*255,0,255).astype(np.uint8)
def job(a):cv2.imwrite(a[1],frame(a[0]),[1,95])
if __name__=='__main__':
    from multiprocessing import Pool
    d=sys.argv[1];os.makedirs(d,exist_ok=True);F=range(TOTAL) if len(sys.argv)<3 else [round(float(x)*FPS) for x in sys.argv[2].split('+')]
    with Pool(4) as p:p.map(job,[(i,f'{d}/{i:04d}.jpg') for i in F],6 if len(F)>60 else 1)
    print(TOTAL,{k:round(v,2) for k,v in T.items()})
