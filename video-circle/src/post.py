# finishing: type, light vignette, encode. usage: post.py frames_dir music.wav out.mp4
import cv2,numpy as np,sys,subprocess,math,os
from PIL import Image,ImageDraw,ImageFont
D,WAV,OUT=sys.argv[1:4];HERE=os.path.dirname(os.path.abspath(__file__));F=lambda s:ImageFont.truetype(HERE+'/font.ttf',s)
B=15;N=720;W,H=1080,1920
def txt(s,sz,track=0):
    f=F(sz);x=[0]
    for c in s:x.append(x[-1]+f.getlength(c)+track)
    im=Image.new('L',(int(x[-1])+40,int(sz*1.5)),0);d=ImageDraw.Draw(im)
    for c,p in zip(s,x):d.text((20+p,int(sz*.12)),c,255,font=f)
    return np.asarray(im,'f4')/255
def put(im,a,cx,cy,op,col=(1,1,1)):
    h,w=a.shape;x=int(cx-w/2);y=int(cy-h/2);x0=max(0,x);x1=min(W,x+w);r=im[y:y+h,x0:x1];r+=(np.array(col[::-1],'f4')-r)*(a[:,x0-x:x1-x,None]*op)
STAMP=[(0,'07:00'),(4,'07:06'),(7,'07:21'),(10,'08:14'),(13,'08:32'),(16,'09:00')]+[(18+i*.5,f'{9+i*20//60:02d}:{i*20%60:02d}') for i in range(15)]+[(25.5,'14:00')]+[(26+i*.5,f'14:{(i+1)*3:02d}') for i in range(8)]+[(30,'ALL DAY'),(34,'18:40'),(38,'20:15'),(41,'22:50'),(44,'06:59'),(47,'07:00')]
C={s:txt(s,54,6) for _,s in STAMP};T1=txt('FOLLOW',118,2);T2=txt('THE CIRCLE',118,2)
yy,xx=np.mgrid[0:H,0:W];vig=(1-.16*np.clip((((xx-W/2)/W)**2+((yy-H/2)/H)**2)*2.0,0,1)**1.4)[...,None].astype('f4');rng=np.random.default_rng(1);G=[rng.normal(0,.006,(H,W,1)).astype('f4') for _ in range(6)]

_c=open(HERE+'/circle.py',encoding='utf8').read();from math import sin,cos,pi,tau,radians as rad
exec(_c[_c.index('def sm('):_c.index('def cam(')].replace('W=2.6',''))
dx=xx-W/2+.5;dy=-(yy-H/2+.5);PHI=np.arctan2(dy,dx)
def rd(f):return cv2.imread(f'{D}/{int(f):04d}.png').astype('f4')/255
def zoom(im,k):
    if k<1.001:return im
    return cv2.warpAffine(im,np.array([[k,0,W/2*(1-k)],[0,k,H/2*(1-k)]],'f4'),(W,H),flags=cv2.INTER_CUBIC)
def obj(b,sh):   # drop object shown at beat b, sequence shifted by sh
    i=int((b-18)*2);rel=(b-18)*2-i;j=(i+sh)%15;f0=math.ceil((18+j*.5)*B);f1=math.ceil((18.5+j*.5)*B);return rd(min(f1-1-(j==14),f0+int(rel*7.5+.01)))
def base(f):
    b=f/B
    if 22<=b<24:                                      # left / right halves cut on alternating quarter beats
        im=obj(b,0);r=obj(b+.25,6);im[:,W//2:]=r[:,W//2:];return im
    if 24<=b<25.5:                                    # four quarters, each a quarter beat apart
        q=[obj(b+o,s) for o,s in((0,0),(.125,4),(.25,8),(.375,11))];im=q[0];h,w=H//2,W//2;im[:h,w:]=q[1][:h,w:];im[h:,w:]=q[2][h:,w:];im[h:,:w]=q[3][h:,:w];return im
    if 36<=b<38:                                      # umbrella panels become the washing machine, one per quarter beat
        im=rd(f);n=int((b-36)*4+1e-6)+1;w=rd(570+(569-f));k=np.floor(((PHI-TH[f])%tau)/(tau/8)).astype(int);m=((7-k)<n)
        im[m]=w[m];return im
    if 5<=b<5.5:return zoom(rd(f),1.25)
    if 5.5<=b<6:return zoom(rd(f),1.62)
    if 18<=b<22:return zoom(rd(f),1+.07*math.exp(-((b*2)%1)*5))
    return rd(f)
def frame(f):
    im=base(f)*vig+G[f%6];b=f/B
    if b<3.4 or b>=47:
        o=1-min(1,max(0,(b-3.1)/.25)) if b<4 else 1
        for t,y in((T1,205),(T2,330)):put(im,t,W/2,y,o)
    s=[x for x in STAMP if x[0]<=b+1e-6][-1]
    if 2.99<b<47 and not 15.6<b<16.1 and not 30<=b<34:
        lum=im[1580:1640,440:640].mean();put(im,C[s[1]],W/2,1610,.95,(.08,.08,.1) if lum>.62 else (1,1,1))
    return np.clip(im*255,0,255).astype('uint8')
if __name__=='__main__':
    if len(sys.argv)>4:
        for f in map(int,sys.argv[4].split('+')):cv2.imwrite(f'p{f:04d}.jpg',frame(f))
    else:
        p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30 -i - -i "{WAV}" -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -shortest -movflags +faststart "{OUT}"',shell=True,stdin=subprocess.PIPE)
        for f in range(N):p.stdin.write(frame(f).tobytes())
        p.stdin.close();sys.exit(p.wait())
