import cv2,numpy as np,subprocess,soundfile as sf
from tl import *
p=subprocess.run('ffmpeg -v error -i film.mp4 -vf scale=90:160 -f rawvideo -pix_fmt rgb24 -',shell=True,capture_output=True).stdout;V=np.frombuffer(p,np.uint8).reshape(-1,160,90,3).astype(np.float32)/255
print('frames',len(V));L=V.mean((1,2,3));bk=[i for i in range(len(L)) if L[i]<.004];print('black runs',[ (round(a/24,2)) for a in bk if a-1 not in bk],[ (round(a/24,2)) for a in bk if a+1 not in bk])
d=np.abs(np.diff(V,axis=0)).mean((1,2,3));print('frozen',[(i) for i in range(len(d)) if d[i]<.0008 and L[i]>.01][:20])
Y=np.where(V<=.04045,V/12.92,((V+.055)/1.055)**2.4)@np.array([.2126,.7152,.0722]);H=cv2.resize  # opposing swings >=10% luminance
ev=np.zeros(Y.shape,np.uint8);ext=Y[0].copy();dr=np.zeros(ext.shape)
for i in range(1,len(Y)):
    dl=Y[i]-ext;m=(np.abs(dl)>=.1)&(np.minimum(Y[i],ext)<.8);ne=m&(np.sign(dl)!=dr);ev[i]=ne;dr=np.where(ne,np.sign(dl),dr);g=np.where(dr>0,np.maximum(ext,Y[i]),np.where(dr<0,np.minimum(ext,Y[i]),ext));ext=np.where(ne,Y[i],g)
c=np.cumsum(ev,0,dtype=np.int32);w=[((c[min(i+60,len(c)-1)]-c[i])>6).mean() for i in range(0,len(c)-1,6)];print('worst >3 flashes/s area %.0f%%'%(100*max(w)),'at beats',[(round(i*6/24,1),round(100*x)) for i,x in enumerate(w) if x>.25])
red=((V[...,0]>.7)&(V[...,1]<.3)).mean((1,2));print('red frames',[round(i/24,2) for i in range(len(red)) if red[i]>.25])
a,sr=sf.read('music.wav');e=np.abs(a).max(1);on=[int(t*.4*sr) for t,s in HIT if s>=1]
print('hit onset ms',[round((np.argmax(e[max(0,o-1200):o+4000]>.35)-min(o,1200))/48,1) for o in on]);print('after cut',e[int(CUT*.4*sr)+10:].max(),'len',len(a)/sr)
