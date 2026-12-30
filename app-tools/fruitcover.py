# python3 app-tools/fruitcover.py 场景.png 水果原图文件夹 ：把捏好的水果摆在人物前面，做成消消乐封面
import sys
from PIL import Image,ImageFilter
bg=Image.open(sys.argv[1]).convert('RGBA');W,H=bg.size
def fr(k,z,a=0):
    im=Image.open(f'{sys.argv[2]}/fr_{k}.png').convert('RGBA');im=im.crop(im.getbbox());im=im.resize((int(z*im.width/max(im.size)),int(z*im.height/max(im.size))),Image.LANCZOS);return im.rotate(a,expand=True,resample=Image.BICUBIC)
L=[('grape',.17,.30,.80,8),('blue',.17,.70,.80,-6),('straw',.19,.42,.765,10),('pear',.20,.58,.76,-8),('peach',.19,.17,.87,8),('banana',.23,.84,.87,-6),('orange',.25,.33,.89,6),('straw',.22,.68,.90,-10),('orange',.29,.505,.89,0)]
for k,z,x,y,a in L:
    im=fr(k,z*W,a);p=(int(x*W-im.width/2),int(y*H-im.height/2));sh=Image.new('RGBA',bg.size);m=Image.new('RGBA',im.size,(20,50,10,130));m.putalpha(im.split()[3].point(lambda v:v*130//255));sh.paste(m,(p[0],p[1]+int(.012*H)),m);bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(W*.008)));bg.alpha_composite(im,p)
bg.convert('RGB').resize((640,640),Image.LANCZOS).save('app-src/k-fruit.jpg',quality=88)
