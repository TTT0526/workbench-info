# post.py FRAMES_DIR mix.wav out.mp4 [sheet] - word captions, action tags, red hits, punch-ins, whip blur
import cv2,numpy as np,sys,os,subprocess,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
D=os.path.dirname(os.path.abspath(__file__));FR,WAV,OUT=sys.argv[1:4];FPS=30;N=339;W,H=1080,1920
Y=(255,232,26);Wh=(255,255,255);G=(57,255,20)
CAP=[(0,1.87,'*LIFTS LEO*',Y),(1.92,3.27,'NO WAY!',Y),(3.30,4.18,'*DISBELIEF*',Y),(4.22,4.56,'WAIT',Wh),(4.56,4.90,'WAIT',Wh),(4.90,5.28,'HOLD STILL',Y),(5.30,5.52,'WHY',Wh),(5.52,5.82,'WOULD YOU',Wh),(5.82,6.02,'DO',Wh),(6.02,6.29,'THAT?!',Wh),(6.30,6.58,"DON'T",Y),(6.58,6.92,'MOVE',Y),(6.95,8.08,'*LIFTS AGAIN*',Y),(8.15,8.40,'ARE YOU',Wh),(8.40,8.80,'KIDDING',Wh),(8.80,9.66,'ME?!',Y),(9.70,10.30,'*SPEECHLESS*',Y),(10.34,10.56,"HE'S",G),(10.56,10.94,'LIGHTER',G),(10.94,11.4,'THAN MY',G)]
RED=[(1.90,2.67),(8.10,8.75)];CUTS=[1.9,2.67,3.3,3.75,4.2,5.2,6.2,6.9,8.1,8.75,9.7,10.05,10.4,11.05]
F=ImageFont.truetype(D+'/Anton-Regular.ttf',128)
def patch(tx,col):
    w=int(F.getlength(tx))+120;im=Image.new('RGBA',(w,260),(0,0,0,0));sh=Image.new('RGBA',(w,260),(0,0,0,0));ImageDraw.Draw(sh).text((60+6,40+10),tx,font=F,fill=(0,0,0,170),stroke_width=12,stroke_fill=(0,0,0,170));sh=sh.filter(ImageFilter.GaussianBlur(7))
    d=ImageDraw.Draw(sh);d.text((60,40),tx,font=F,fill=col+(255,),stroke_width=11,stroke_fill=(0,0,0,255));return np.array(sh).astype(np.float32)
P=[patch(c[2],c[3]) for c in CAP];rng=np.random.default_rng(1)
def frame(i):
    t=i/FPS;im=cv2.imread(f'{FR}/{i:04d}.jpg').astype(np.float32)
    z=1.;dx=dy=0.
    for a,b in RED:
        if a<=t<b:u=t-a;z*=1.07+.09*math.exp(-u*9)+.02*u;dx+=rng.normal()*9;dy+=rng.normal()*9
    for c in CAP:
        u=t-c[0]
        if 0<=u<.2 and c[0]>0:z*=1+.035*math.exp(-u*16)
    if z!=1 or dx:
        M=np.float32([[z,0,W/2*(1-z)+dx],[0,z,H*.42*(1-z)+dy]]);im=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    for c in CUTS:                                   # whip: smear the two frames around every cut
        k=round(c*FPS)
        if i in(k-1,k):
            n=71 if i==k-1 else 41;im=cv2.blur(im,(n,1))
    r=0
    for a,b in RED:
        if a<=t<b+.1:r=max(r,min(1,(b+.1-t)/.1))
    if r:
        l=im@np.float32([.114,.587,.299]);red=np.stack([im[...,0]*.42+12,im[...,1]*.36,np.clip(im[...,2]*.5+l*.85+38,0,255)],2);im=im*(1-r)+red*r
    im=np.clip((im-127)*1.06+127+3,0,255);im+=rng.normal(0,2.2,im.shape[:2])[...,None]
    for c,p in zip(CAP,P):
        if c[0]<=t<c[1]:
            u=t-c[0];s=1+.22*math.exp(-u*22);s*=min(1,960/(p.shape[1]-60));q=cv2.resize(p,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_LINEAR);h,w=q.shape[:2];x0=(W-w)//2;y0=int(H*.655)-h//2;x1=max(0,x0);q=q[:,x1-x0:x1-x0+W];w=q.shape[1];a=q[...,3:]/255;im[y0:y0+h,x1:x1+w]=im[y0:y0+h,x1:x1+w]*(1-a)+q[...,2::-1]*a
    return np.clip(im,0,255).astype(np.uint8)
if len(sys.argv)>4:
    L=[frame(int(float(x)*FPS)) for x in sys.argv[4].split('+')];cv2.imwrite(OUT,np.hstack([cv2.resize(x,(270,480),interpolation=cv2.INTER_AREA) for x in L]));sys.exit()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',WAV,'-c:v','libx264','-preset','slow','-crf','15','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-shortest','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
for i in range(N):p.stdin.write(frame(i).tobytes())
p.stdin.close();p.wait();print('ok')
