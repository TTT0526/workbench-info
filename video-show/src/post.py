# post: designed transitions between scenes + bloom/grain, 4:3 window inside 9:16, mux with FUNK 130.  python post.py FRAMES_DIR WAV OUT.mp4 | python post.py test A.jpg B.jpg OUT.jpg
import sys,os,subprocess,cv2,numpy as np
H,W=810,1080;SC=[('title',0,55),('form',55,110),('grav',110,165),('usa',165,193),('fra',193,221),('jpn',221,248),('chn',248,276),('weave',276,331),('order',331,386),('angle',386,441),('end',441,474)]
sm=lambda u:(lambda u:u*u*(3-2*u))(np.clip(u,0,1));eo=lambda u:1-(1-np.clip(u,0,1))**3;rng=np.random.default_rng(7)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def aff(img,s=1.,ang=0.,tx=0.,ty=0.):
    M=cv2.getRotationMatrix2D((W/2,H/2),ang,s);M[0,2]+=tx;M[1,2]+=ty;return cv2.warpAffine(img,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
def t_light(A,B,u):                      # the sunlight floods the frame, the next room is found inside the glare
    if u<.5:k=(u/.5)**2;return A+(1-A)*k*.92
    k=(1-(u-.5)/.5)**2;return B+(1-B)*k*.92
def t_fall(A,B,u):                       # the picture itself falls out of frame
    d=int(H*1.05*u*u);O=aff(B,1.05-.05*sm(u)).copy()*(.35+.65*sm(u))
    if d<H:
        a=cv2.blur(A,(1,1+int(60*u)));O[d:]=a[:H-d];e=min(d,26)
        if e>0:O[d-e:d]*=np.linspace(1,.45,e,dtype=np.float32)[:,None,None]
    return O
def t_zoom(A,B,u):                       # push through the darkness into the lights
    a=aff(A,1+2.2*u*u);b=aff(B,.80+.20*eo(u));k=sm((u-.25)/.45);return a*(1-k)+b*k
def t_tri(A,B,u):                        # three panels drop in turn - bleu, blanc, rouge
    O=A.copy()
    for k in range(3):
        v=eo((u*1.55-.26*k));d=int(H*v);x0,x1=k*W//3,(k+1)*W//3
        if d>0:O[:d,x0:x1]=B[H-d:,x0:x1]
        if 0<d<H:e=min(22,H-d);O[d:d+e,x0:x1]*=np.linspace(.45,1,e,dtype=np.float32)[:,None,None]
    return O
def t_shoji(A,B,u):                      # the picture parts in the middle like sliding paper doors
    d=int(W/2*sm(u));O=aff(B,1.06-.06*sm(u)).copy()
    if d<W//2:
        O[:,:W//2-d]=A[:,d:W//2];O[:,W//2+d:]=A[:,W//2:W-d]
        for sgn,x in((-1,W//2-d),(1,W//2+d)):
            e=min(30,d)
            if e>0:
                g=np.linspace(.4,1,e,dtype=np.float32)[None,:,None]
                if sgn<0:O[:,x:x+e]*=g
                else:O[:,x-e:x]*=g[:,::-1]
    return O
NZ=cv2.GaussianBlur(rng.random((H,W)).astype(np.float32),(0,0),28);NZ=(NZ-NZ.min())/(NZ.max()-NZ.min());NF=cv2.GaussianBlur(rng.random((H,W)).astype(np.float32),(0,0),5);NF=(NF-NF.min())/(NF.max()-NF.min())
def t_ink(A,B,u):                        # ink spreading through wet paper
    f=np.hypot((xx-W*.36)/W,(yy-H*.5)/W)*1.25+.42*NZ+.10*NF;m=np.clip((u*1.35-f)/.05,0,1)[...,None];edge=np.clip(1-np.abs(u*1.35-f-.03)/.05,0,1)[...,None];return (A*(1-m)+B*m)*(1-.75*edge)
ST=18;RJ=rng.random(H//ST+1)
def t_weave(A,B,u):                      # the next picture is woven in, thread by thread, from alternate sides
    O=A.copy()
    for j in range(H//ST+1):
        v=eo(u*1.5-.5*RJ[j]);d=int(W*v);y0,y1=j*ST,min(H,(j+1)*ST)
        if d<=0:continue
        if j%2:O[y0:y1,:d]=B[y0:y1,:d]
        else:O[y0:y1,W-d:]=B[y0:y1,W-d:]
    return O
TX,TY=6,4;TD=rng.permutation(TX*TY)/(TX*TY)
def t_tiles(A,B,u):                      # the picture breaks into tiles that turn over out of order
    O=(A*(1-u)+B*u)*.45;tw,th=W//TX,H//TY
    for k in range(TX*TY):
        i,j=k%TX,k//TX;v=float(np.clip((u-TD[k]*.55)/.45,0,1));src=A if v<.5 else B;s=abs(np.cos(np.pi*v));w_=max(1,int(tw*s));t=src[j*th:(j+1)*th,i*tw:(i+1)*tw];w_=min(w_,tw);O[j*th:(j+1)*th,i*tw+(tw-w_)//2:i*tw+(tw-w_)//2+w_]=cv2.resize(t,(w_,th),interpolation=cv2.INTER_AREA)*(.7+.3*s)
    return O
def t_roll(A,B,u):                       # the camera rolls off one floor and lands on another
    acc=0
    for q in(-.06,0,.06):
        v=float(np.clip(u+q,0,1));k=float(sm((v-.3)/.4));acc=acc+aff(A,1+.5*v*v,-75*v*v)*(1-k)+aff(B,1.5-.5*eo(v),75*(1-eo(v)))*k
    return acc/3
def t_iris(A,B,u,c=(.72,.42)):           # everything closes into the red dot, and the last room opens out of it
    r=np.hypot(xx-W*c[0],yy-H*c[1]);R=(u**1.7)*np.hypot(W,H)*.85;m=np.clip((R-r)/4,0,1)[...,None];ring=np.clip(1-np.abs(r-R-10)/14,0,1)[...,None];return (A*(1-m)+B*m)*(1-.55*ring*(1-m))
TR=[t_light,t_fall,t_zoom,t_tri,t_shoji,t_ink,t_weave,t_tiles,t_roll,t_iris];HALF=3
VG=(1-.16*np.clip(np.hypot((xx-W/2)/(W/2),(yy-H/2)/(H/2))-.55,0,1)**2)[...,None].astype(np.float32)
def finish(x,g):
    hi=np.clip(x-.74,0,1);x=x+cv2.GaussianBlur(hi,(0,0),16)*.55+cv2.GaussianBlur(hi,(0,0),48)*.35;x=x*VG+np.random.default_rng(g).normal(0,.011,(H,W,1)).astype(np.float32);return np.clip(x*255,0,255).astype(np.uint8)
if sys.argv[1]=='test':
    A=cv2.resize(cv2.imread(sys.argv[2]),(W,H)).astype(np.float32)/255;B=cv2.resize(cv2.imread(sys.argv[3]),(W,H)).astype(np.float32)/255;R=[]
    for f in TR:R.append(np.hstack([cv2.resize(finish(f(A,B,(k+.5)/6),k),(270,203)) for k in range(6)]))
    cv2.imwrite(sys.argv[4],np.vstack(R));sys.exit()
src,wav,out=sys.argv[1:4];N=503
def load(tag,g):
    f=os.path.join(src,tag,f'{g:04d}.jpg');x=cv2.imread(f)
    if x is None:MISS.append((tag,g));return np.zeros((H,W,3),np.float32)
    if x.shape[:2]!=(H,W):x=cv2.resize(x,(W,H),interpolation=cv2.INTER_AREA)
    return x.astype(np.float32)/255
MISS=[];p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-i',wav,'-t','16.76','-c:v','libx264','-crf','15','-preset','slow','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-movflags','+faststart',out],stdin=subprocess.PIPE)
for g in range(N):
    F=np.zeros((1920,1080,3),np.uint8)
    if g<474:
        i=max(k for k,s in enumerate(SC) if g>=s[1]);x=None
        for k in range(1,len(SC)):
            G=SC[k][1]
            if G-HALF<=g<G+HALF:x=TR[k-1](load(SC[k-1][0],g),load(SC[k][0],g),(g-(G-HALF)+.5)/(2*HALF))
        if x is None:x=load(SC[i][0],g)
        F[555:1365]=finish(x,g)
    p.stdin.write(F.tobytes())
p.stdin.close();p.wait();print('missing',MISS[:12],len(MISS))
