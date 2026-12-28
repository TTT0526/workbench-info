import cv2,numpy as np,subprocess,sys,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from tl import *
W,H=1080,1920;F=lambda n,s:ImageFont.truetype(f'../fonts/{n}.ttf',s)
INK=(38,30,24);IND=(30,46,168);GR=(38,39,44);TEA=(12,118,98);RED=(205,14,38);SIL=(98,108,128);AMB=(190,92,0)
def layer(lines,halo=0):
    """lines: (y,[(text,font,size,color)])"""
    im=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(im)
    for y,seg in lines:
        w=sum(d.textlength(t,F(f,s)) for t,f,s,c in seg);x=(W-w)/2
        for t,f,s,c in seg:d.text((x,y),t,font=F(f,s),fill=c+(255,),anchor='ls');x+=d.textlength(t,F(f,s))
    if halo:
        a=im.split()[3].filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(halo));a=a.point(lambda v:min(255,int(v*1.7)))
        bg=Image.new('RGBA',(W,H),(250,240,224,0));bg.putalpha(a);bg.alpha_composite(im);im=bg
    a=np.asarray(im).astype('f');a[...,:3]*=a[...,3:]/255;return a[...,[2,1,0,3]]
vd=np.load('vodur.npy');e=lambda i:VO[i]+vd[i]
Y=1545;S=74
def cap(main,sub=None):
    L=[(Y,[(t,'black',int(S*k),c) for t,c,k in main])]
    if sub:L.append((Y+62,[(sub,'sans',36,(84,72,60))]))
    return layer(L)
CAPS=[ # t0,t1,layer,mode
 (0,2.55,layer([(730,[('2026 年','serif',112,INK)]),(900,[('你真正活了几天？','serif',118,INK)])],16),'hook'),
 (VO[1],5.75,cap([('一颗 = 一天',INK,1)]),'c'),
 (VO[2],8.4,cap([('睡觉 ',INK,1),('−122',IND,1.25)],'每天 8 小时'),'c'),
 (VO[3],11.0,cap([('上班和通勤 ',INK,1),('−93',GR,1.25)],'每天 9 小时 × 248 个工作日'),'c'),
 (VO[4],13.75,cap([('吃饭 洗澡 家务 ',INK,1),('−60',TEA,1.25)],'每天约 3 小时 56 分 · 国家统计局'),'c'),
 (VO[5],16.4,cap([('剩下 ',INK,1),('90 颗',AMB,1.15),('，才是你的',INK,1)]),'c'),
 (VO[6],18.3,cap([('直到，你拿起手机',INK,1)]),'c'),
 (VO[7],21.6,cap([('每天 3 小时 ',INK,1),('−46',SIL,1.25)]),'c'),
 (VO[8],24.85,cap([('如果只陪爸妈吃过 ',INK,.95),('20 顿饭',RED,1.05)],'按一顿 1 小时算'),'c'),
 (VO[9],27.1,cap([('加起来，',INK,1),('还不到一颗',RED,1.1)],'20 小时 ÷ 24 = 0.83 天'),'c'),
 (VO[10],30.5,cap([('2027 年的 ',INK,.95),('365 颗',AMB,1.1),('，正在落下',INK,.95)]),'c'),
 (VO[11],32.42,cap([('第一颗，',INK,1.1),('你想给谁？',RED,1.1)]),'c')]
yy,xx=np.mgrid[0:H,0:W];vig=1-.11*np.clip((((xx-W/2)/(W*.75))**2+((yy-H*.45)/(H*.72))**2),0,1)[...,None]**1.5
vig=vig.astype('f');rg=np.random.default_rng(1);grain=[cv2.GaussianBlur(rg.normal(0,1,(H,W)).astype('f'),(0,0),.7)[...,None]*2.6 for _ in range(6)]
eo=lambda u:1-(1-min(1,max(0,u)))**4
def comp(f,cover=False,d='fr'):
    im=cv2.imread(f'{d}/{f:04d}.jpg').astype('f');im=cv2.resize(im,(W,H),interpolation=cv2.INTER_LANCZOS4)
    b=cv2.GaussianBlur(im,(0,0),1.3);im=im+.45*(im-b)
    sm=cv2.resize(np.clip(im-205,0,50),(W//4,H//4));gl=cv2.resize(cv2.GaussianBlur(sm,(0,0),14),(W,H));im=(im+.35*gl)*vig
    t=f/FPS
    for a,z,L,m in CAPS:
        if not(a<=t<z):continue
        if m=='hook':u=1 ;o=1-eo((t-z+.25)/.25);dy=0
        else:u=eo((t-a)/.35);o=u*(1-eo((t-z+.2)/.2));dy=(1-u)*26
        l=L if dy<.3 else cv2.warpAffine(L,np.float32([[1,0,0],[0,1,dy]]),(W,H));im=im*(1-l[...,3:]/255*o)+l[...,:3]*o
    return np.clip(im+grain[f%6],0,255).astype('uint8')
if __name__=='__main__':
    if sys.argv[1]=='still':
        for f in map(int,sys.argv[3:]):cv2.imwrite(f'cp_{f:04d}.jpg',cv2.resize(comp(f,d=sys.argv[2]),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
    else:
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 {o}'.split(),stdin=subprocess.PIPE)
        for f in range(a,b):p.stdin.write(comp(f).tobytes())
        p.stdin.close();sys.exit(p.wait())
