# python3 app-tools/icons.py 原图文件夹 ：描深色边、裁好、存成 app-src/ui/*.webp
import sys,os,glob
from PIL import Image,ImageFilter,ImageChops,ImageEnhance
src=sys.argv[1]
for f in sorted(glob.glob(src+'/*.png')):
    n=os.path.basename(f)[:-4];im=Image.open(f).convert('RGBA');pad=Image.new('RGBA',(580,580));pad.paste(im,(34,34));im=pad;a=im.split()[3];rgb=ImageEnhance.Contrast(ImageEnhance.Color(im.convert('RGB')).enhance(1.38)).enhance(1.08);rgb.putalpha(a);im=rgb
    d=a.filter(ImageFilter.GaussianBlur(5)).point(lambda v:min(255,max(0,(v-18)*7)));d=ImageChops.lighter(d,a.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(1.5)))
    base=Image.new('RGBA',im.size,(74,28,10,255));base.putalpha(d);base.alpha_composite(im);bb=base.getbbox();c=base.crop(bb);s=max(c.size);q=Image.new('RGBA',(s,s));q.paste(c,((s-c.width)//2,(s-c.height)//2))
    z=320 if n.startswith('pack') else 200 if n.startswith('fd_') else 160;q.resize((z,z),Image.LANCZOS).save(f'app-src/ui/{n}.webp',quality=90,method=6)
