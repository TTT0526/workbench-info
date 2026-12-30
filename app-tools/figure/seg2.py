from PIL import Image,ImageFilter,ImageDraw
import numpy as np
from scipy import ndimage as nd
o=Image.open('fg.png');a=np.asarray(o).astype(int);H,W=a.shape[:2]
near=(np.abs(a[...,:3]-247).max(2)<9)
l,n=nd.label(near);al=a[...,3]>128
for x,y in[(590,555),(205,556),(620,520),(560,570),(55,690),(48,720),(640,830),(805,790),(150,800),(185,570),(640,560)]:
    if l[y,x]:al&=~nd.binary_dilation(l==l[y,x],iterations=1)
al=nd.binary_erosion(al,iterations=3);al=nd.binary_opening(al,iterations=1)
P=150;Q=70;c=np.zeros((H+P+40,W+2*Q,4),np.uint8);c[P:P+H,Q:Q+W,:3]=a[...,:3];c[P:P+H,Q:Q+W,3]=al*255
# 头顶补一小块圆的头发
row=P+4;xs=np.where(c[row,:,3]>0)[0];x0,x1=xs.min(),xs.max();cx=(x0+x1)/2;rx=(x1-x0)/2
top=np.asarray(o)[8:60,:, :3]
for x in range(x0,x1+1):
    h=int(58*(1-((x-cx)/rx)**2))
    for k in range(0,h+1):
        y=row-k;c[y,x,:3]=top[min(51,k//2+2),int(min(W-1,max(0,x-Q)))];c[y,x,3]=255
im=Image.fromarray(c);m=im.getchannel('A').filter(ImageFilter.GaussianBlur(1.2));im.putalpha(m)
s=max(im.size);sq=Image.new('RGBA',(int(s/.88),)*2,(0,0,0,0));sq.paste(im,((sq.width-im.width)//2,(sq.height-im.height)//2));sq=sq.resize((1024,1024),3);sq.save('in.png')
g=Image.new('RGB',sq.size,(127,127,127));g.paste(sq,mask=sq.getchannel('A'));g.save('in-grey.png')
