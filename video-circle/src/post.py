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
C={s:txt(s,54,6) for _,s in STAMP};T1=txt('FOLLOW',150,2);T2=txt('THE CIRCLE',150,2)
yy,xx=np.mgrid[0:H,0:W];vig=(1-.16*np.clip((((xx-W/2)/W)**2+((yy-H/2)/H)**2)*2.0,0,1)**1.4)[...,None].astype('f4');rng=np.random.default_rng(1);G=[rng.normal(0,.006,(H,W,1)).astype('f4') for _ in range(6)]
def frame(f):
    im=cv2.imread(f'{D}/{f:04d}.png').astype('f4')/255*vig+G[f%6];b=f/B
    if b<3.4:
        for k,(t,y,t0) in enumerate(((T1,270,0),(T2,430,0))):
            o=1-min(1,max(0,(b-3.1)/.25));put(im,t,W/2,y,o)
    s=[x for x in STAMP if x[0]<=b+1e-6][-1];u=(b-s[0])*B;col=(1,1,1)
    dark=.0;op=.95 if not (15.6<b<16.1) else 0
    if b>2.99 or b<0:put(im,C[s[1]],W/2,1610-0*u,op*min(1,(u+1)/2))
    return np.clip(im*255,0,255).astype('uint8')
if __name__=='__main__':
    if len(sys.argv)>4:
        for f in map(int,sys.argv[4].split('+')):cv2.imwrite(f'p{f:04d}.jpg',frame(f))
    else:
        p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30 -i - -i "{WAV}" -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -shortest -movflags +faststart "{OUT}"',shell=True,stdin=subprocess.PIPE)
        for f in range(N):p.stdin.write(frame(f).tobytes())
        p.stdin.close();sys.exit(p.wait())
