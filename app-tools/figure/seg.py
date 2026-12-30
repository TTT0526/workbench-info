from PIL import Image,ImageDraw,ImageFilter
import numpy as np
from scipy import ndimage as nd
r=Image.open('参考图.png').convert('RGB')
r=r.resize((r.width*2,r.height*2),3);a=np.asarray(r).astype(int);print(a.shape,a[4,4],a[-4,4])
bg=(np.abs(a-np.array(a[-4,4])).max(2)<5);l,n=nd.label(bg);sz=nd.sum(bg,l,range(1,n+1));keep=np.zeros_like(bg)
b=set(np.unique(np.concatenate([l[:,0],l[:,-1],l[-1],l[0]])))-{0}
for i in b:keep|=l==i
fg=nd.binary_opening(~keep,iterations=1);fg=nd.binary_fill_holes(fg) if 0 else fg
l,n=nd.label(fg);sz=nd.sum(fg,l,range(1,n+1));fg=l==(1+np.argmax(sz));m=Image.fromarray((fg*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1))
o=r.convert('RGBA');o.putalpha(m);o.save('fg.png');t=Image.new('RGB',o.size,(255,0,255));t.paste(o,mask=m);t.save('fgv.png')
