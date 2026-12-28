from PIL import Image,ImageDraw
import numpy as np
W,H=760,1550;n=5;im=Image.new('RGB',(W,H*n))
pal=[((255,94,98),(120,40,200)),((0,210,255),(20,40,160)),((255,200,60),(240,60,110)),((90,240,170),(0,90,130)),((255,120,220),(70,60,230))]
for k in range(n):
    y,x=np.mgrid[0:H,0:W];a=np.array(pal[k][0]);b=np.array(pal[k][1]);t=y/H*.75+x/W*.25
    t=np.clip(t+.12*np.sin(x/140+k)*np.cos(y/210),0,1)[...,None]
    g=Image.fromarray((a*(1-t)+b*t).astype('uint8'));d=ImageDraw.Draw(g,'RGBA')
    d.ellipse((-150+k*130,250,450+k*130,850),fill=(255,255,255,46));d.ellipse((250-k*40,700,900-k*40,1350),fill=(0,0,0,30))
    d.polygon([(330,680),(330,860),(480,770)],fill=(255,255,255,235))
    d.ellipse((635,800,680,845),fill='white');d.ellipse((670,800,715,845),fill='white');d.polygon([(637,832),(713,832),(675,878)],fill='white')
    d.rounded_rectangle((637,950,713,1012),24,fill='white');d.polygon([(655,1005),(690,1005),(655,1032)],fill='white')
    d.polygon([(640,1130),(715,1095),(690,1170),(675,1140)],fill='white')
    d.rounded_rectangle((50,1330,400,1362),16,fill=(255,255,255,220));d.rounded_rectangle((50,1390,540,1414),12,fill=(255,255,255,140))
    im.paste(g,(0,H*k))
im.save('feed.png')
