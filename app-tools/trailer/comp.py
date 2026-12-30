import subprocess,sys,os,glob
import numpy as np
from PIL import Image,ImageDraw
W,H,FPS=1920,1080,30;BAR=1.875
# 段落：文件夹, 起始格, 小节数, 字幕, 播放倍速
S=[('open',38,2,'a'),('open',262,1.5,'b'),('open',508,2.5,'c'),('vil',0,1.5,'d'),('crab',178,1,'e'),('crab',398,1.5,'e'),('sail',42,1.5,'f'),('ice',14,1,'g'),('vol',46,1.5,'g'),('jun',22,1,'g'),('sky',20,1,'g'),('ball',4,1,'h'),('zombie',6,1,'h'),('top',6,1,'h'),('run',6,1,'h'),('END',0,3.1,'t')]
prev=len(sys.argv)>1 and sys.argv[1]=='p'
cap={k:Image.open(f'c-{k}.png').convert('RGBA') for k in'abcdefght'}
fi={d:{int(os.path.basename(f)[:4]):f for f in glob.glob(f'f/{d}/*.jpg')} for d in{s[0] for s in S}}
end=Image.open('end.png').convert('RGB')
mn=lambda k:np.asarray(Image.open(fi['open'][k]).resize((64,36))).mean()
M={k:mn(k) for k in range(288,330)};b0=M[290];FA=max(k for k in M if k<305 and M[k]<b0+14 and all(M[q]<b0+14 for q in range(288,k)));FB=min(k for k in M if k>FA+2 and M[k]<178);print('白闪',FA,FB)
T=[];t=0
for s in S:T.append((t,t+s[2]*BAR));t+=s[2]*BAR
N=round(t*FPS);print('总长',round(t,2),'秒',N,'格')
def ez(x):x=max(0,min(1,x));return x*x*(3-2*x)
def frame(i,sec):
    d,a,b,c=S[i][0],S[i][1],S[i][2],S[i][3];u=(sec-T[i][0]);L=b*BAR
    if d=='END':
        z=1.06-.06*ez(u/4.2);w,h=end.size;cw=h*16/9/z;ch=h/z;x=60+(h*16/9-cw)*.6;y=(h-ch)*.6;return end.resize((W,H),Image.BICUBIC,box=(x,y,x+cw,y+ch))
    k=a+int(round(u*FPS));F=fi[d];ks=sorted(F);k=max(ks[0],min(ks[-1],k))
    while k not in F:k-=1
    im=Image.open(F[k]).convert('RGB')
    if d in('open','crab'):# 过场的黑边裁掉
        g=np.asarray(im.resize((8,im.height)).convert('L')).max(1);b0=0
        while b0<im.height//4 and g[b0]<14:b0+=1
        if b0>2:b0+=2;hh=im.height-2*b0;ww=hh*16/9;im=im.resize((W,H),Image.BICUBIC,box=((im.width-ww)/2,b0,(im.width+ww)/2,b0+hh))
    if d=='open' and FA<k<FB:# 大招的白闪：换成从挥勺慢慢亮到金光
        q=(k-FA)/(FB-FA);A=Image.open(F[FA]).convert('RGB').resize((W,H),Image.BICUBIC);C=Image.open(F[FB]).convert('RGB').resize((W,H),Image.BICUBIC);im=Image.blend(A,C,ez(q));g=.3*np.sin(q*np.pi);im=Image.blend(im,Image.new('RGB',(W,H),(255,214,120)),float(g))
    # 进镜头时轻轻往前送，再稳下来
    z=1+.045*(1-ez(u/.45))+.018*(u/L);
    if z>1.001:cw,ch=W/z,H/z;im=im.resize((W,H),Image.BICUBIC,box=((W-cw)/2,(H-ch)/2,(W+cw)/2,(H+ch)/2))
    return im
out='prev.mp4' if prev else 'trailer.mp4';sz=(640,360) if prev else (W,H)
if not prev:
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','mix.wav','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-shortest','-movflags','+faststart',out],stdin=subprocess.PIPE)
XF=.16;sheet=[]
for n in range(N):
    if prev and n%15:continue
    sec=n/FPS;i=next(j for j,(a,b) in enumerate(T) if sec<b or j==len(T)-1);im=frame(i,sec);u=sec-T[i][0]
    if i and u<XF:im=Image.blend(frame(i-1,T[i-1][1]-1e-3+0*u),im,ez((u+.02)/XF))
    # 字幕：同一句跨镜头时不重新出现
    c=S[i][3];j0=i
    while j0 and S[j0-1][3]==c:j0-=1
    j1=i
    while j1<len(S)-1 and S[j1+1][3]==c:j1+=1
    v=ez((sec-T[j0][0]-.12)/.32)*(1 if c=='t' else ez((T[j1][1]-sec)/.22))
    if v>0:
        o=cap[c]
        if v<1:o=o.copy();o.putalpha(o.getchannel('A').point(lambda x:int(x*v)))
        dy=int((1-ez((sec-T[j0][0]-.12)/.42))*26);im.paste(o,(0,dy),o)
    if sec>t-.55:im=Image.blend(im,Image.new('RGB',(W,H)),ez((sec-t+.55)/.5))
    if prev:sheet.append((round(sec,1),im.resize((320,180))))
    else:p.stdin.write(im.tobytes())
if prev:
    c=8;o=Image.new('RGB',(c*320,-(-len(sheet)//c)*180))
    for q,(s,a) in enumerate(sheet):ImageDraw.Draw(a).text((4,2),str(s),fill='yellow');o.paste(a,(q%c*320,q//c*180))
    o.save('P.png');print(o.size)
else:p.stdin.close();p.wait();print('完成')
