from cutmap import KEEP,DUR
import cv2,numpy as np,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920;rng=np.random.default_rng(1)
def font(s):
    f=ImageFont.truetype('../fonts/InterTight%5Bwght%5D.ttf',s);f.set_variation_by_axes([850]);return f
def text(lines,size,y,lh=1.08):
    im=Image.new('L',(W,H));d=ImageDraw.Draw(im);f=font(size)
    for k,l in enumerate(lines):d.text((W/2,y+k*size*lh),l,font=f,fill=255,anchor='mm')
    a=np.array(im)/255.;return a[...,None],cv2.GaussianBlur(a,(0,0),14)[...,None]
yy,xx=np.mgrid[0:H,0:W];vig=(1-.20*np.clip(np.hypot((xx-W/2)/W,(yy-H/2)/H)*1.5-.25,0,1)**2)[...,None]
def grade(p,g=True):
    x=cv2.imread(p).astype('f')/255;x=cv2.resize(x,(W,H),interpolation=cv2.INTER_LANCZOS4);x=np.clip(x+.35*(x-cv2.GaussianBlur(x,(0,0),1.6)),0,1)
    b=cv2.resize(np.maximum(x-.62,0),(W//4,H//4),interpolation=cv2.INTER_AREA);b=cv2.resize(cv2.GaussianBlur(b,(0,0),7)+.6*cv2.GaussianBlur(b,(0,0),22),(W,H));x=1-(1-x)*(1-np.clip(b*.75,0,1));x=x**.84*vig;g_=x.mean(2,keepdims=True);x=np.clip(g_+(x-g_)*1.14,0,1)
    return x+(rng.normal(size=(H//2,W//2,1)).astype('f').repeat(2,0).repeat(2,1)*.010 if g else 0)
def put(x,T,a=1,c=(1,1,1)):return (x*(1-.55*a*T[1]))*(1-a*T[0])+np.array(c)*a*T[0]
def yuv(x):return (np.clip(x,0,1)*255+.5).astype('uint8').tobytes()
if __name__=='__main__':
    T=text(["Never let your foot","hang off the bed."],88,250)
    p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 12 -i - -i final.wav -vf fps=24,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset medium -crf 16 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -t 23.1667 -movflags +faststart film.mp4'.split(),stdin=subprocess.PIPE)
    for i in KEEP:
        x=grade(f'fr/{i:04d}.png')
        if i<30:x=put(x,T,min(1,(30-i)/4))
        p.stdin.write(yuv(x))
    p.stdin.close();sys.exit(p.wait())
