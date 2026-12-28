import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
def g(p,w,h):
    x=cv2.imread(p)[:,:,:3].astype('float32')/255;x=cv2.resize(x,(w,h),interpolation=cv2.INTER_CUBIC).clip(0,1)
    b=cv2.GaussianBlur(np.clip(x-.55,0,1),(0,0),w/60);return np.clip(x**.84+b*.7,0,1)
b=g('banner0.png',2560,1440);a=g('avatar0.png',800,800)
f=ImageFont.truetype('../fonts/InterTight%5Bwght%5D.ttf',74);f.set_variation_by_axes([800])
m=Image.new('L',(2560,1440));d=ImageDraw.Draw(m)
for i,l in enumerate(['Something under','the bed is on','your side.']):d.text((1385,596+i*82),l,font=f,fill=255)
m=(np.array(m).astype('float32')/255)[...,None];s=cv2.GaussianBlur(m,(0,0),14)[...,None]
b=b*(1-.6*np.clip(s*1.6,0,1));b=b*(1-m)+m*.97
cv2.imwrite('banner.jpg',(b*255).astype('uint8'),[1,93]);cv2.imwrite('avatar.png',(a*255).astype('uint8'))
c=b[509:931].copy();cv2.rectangle(c,(507,0),(2053,421),(0,1,0),2)
q=np.zeros((422,120,3));q[160:258,10:108]=cv2.resize(a,(98,98),interpolation=3)
cv2.imwrite('art.jpg',(np.vstack([cv2.resize(b,(1400,788)),cv2.resize(np.hstack([c,cv2.resize(a,(422,422)),q]).astype('float64'),(1400,190))])*255).astype('uint8'))
