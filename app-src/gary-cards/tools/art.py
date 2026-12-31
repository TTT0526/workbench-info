# 开发用：把 art.mjs 拍的图裁好、加白边、存成 webp。python3 tools/art.py 原图文件夹 输出文件夹
import sys,os
from PIL import Image,ImageFilter,ImageDraw
I,O=sys.argv[1:3]
HUM='gary garyh dave pig frog orange shark granny panda ninja astro idol pumpkin straw robot dino alien octo goldie knight'.split()
def sticker(p,o,size=(240,250),out=5,hum=0):
    im=Image.open(p).convert('RGBA');a=im.split()[3].point(lambda v:0 if v<10 else v);b=a.getbbox();im=im.crop(b)
    if hum:im=im.crop((0,0,im.width,round(im.height*.7)));q=im.split()[3].getbbox();im=im.crop(q)
    w,h=size;k=min((w-out*4)/im.width,(h-out*4)/im.height);im=im.resize((max(1,round(im.width*k)),max(1,round(im.height*k))),Image.LANCZOS)
    c=Image.new('RGBA',size,(0,0,0,0));c.paste(im,((w-im.width)//2,h-im.height-(0 if hum else out*2)),im)
    A=c.split()[3];m=A.point(lambda v:255 if v>60 else 0)
    for _ in range(out):m=m.filter(ImageFilter.MaxFilter(3))
    m=m.filter(ImageFilter.GaussianBlur(.9));sh=Image.new('RGBA',size,(60,20,30,0));sh.putalpha(m.transform(size,Image.AFFINE,(1,0,0,0,1,-3)).filter(ImageFilter.GaussianBlur(2.2)).point(lambda v:int(v*.5)))
    wt=Image.new('RGBA',size,(255,255,255,0));wt.putalpha(m);r=Image.alpha_composite(Image.alpha_composite(sh,wt),c);r.save(o,'WEBP',quality=86,method=6)
for f in sorted(os.listdir(I)):
    k=f[:-4]
    if k[0]=='a' and k[1:].isdigit():Image.open(I+'/'+f).convert('RGB').resize((480,300),Image.LANCZOS).save(O+'/'+k+'.webp','WEBP',quality=80,method=6)
    else:sticker(I+'/'+f,O+'/'+k+'.webp',(320,300) if k.startswith('box') else (240,250),hum=k in HUM)
# 牌组的小图：三张牌叠在一起
c=Image.new('RGBA',(150,150),(0,0,0,0))
for k,ang,x,q in(('dave',16,4,(150,200,240)),('goose',0,30,(255,200,110)),('gary',-14,54,(255,150,150))):
    d=Image.new('RGBA',(82,108),(0,0,0,0));D=ImageDraw.Draw(d);D.rounded_rectangle((0,0,81,107),14,fill=(74,32,8,255));D.rounded_rectangle((4,4,77,103),11,fill=q+(255,));g=Image.open(O+'/'+k+'.webp').convert('RGBA').resize((74,77));d.alpha_composite(g,(4,14));d=d.rotate(ang,expand=True,resample=Image.BICUBIC);c.alpha_composite(d,(max(0,x-8),18 if ang else 6))
c.save(O+'/deck.webp','WEBP',quality=88)
