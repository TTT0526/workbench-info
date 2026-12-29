# post: every scene change already happens inside the picture, so this only blends the 3 frames around each hidden cut, adds a little glow and grain,
# places the 4:3 picture in a 9:16 frame and muxes FUNK 130.   python post.py FRAMES_DIR WAV OUT.mp4
import sys,os,subprocess,cv2,numpy as np
H,W=810,1080;SC=[('title',0,55),('form',55,110),('grav',110,165),('usa',165,193),('fra',193,221),('jpn',221,248),('chn',248,276),('weave',276,331),('order',331,386),('angle',386,441),('end',441,474)]
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);VG=(1-.14*np.clip(np.hypot((xx-W/2)/(W/2),(yy-H/2)/(H/2))-.6,0,1)**2)[...,None].astype(np.float32)
SHD=np.array([.034,.014,-.012],np.float32);HIL=np.array([-.030,.004,.024],np.float32);LUM=np.array([.114,.587,.299],np.float32)
def grade(x):                                   # one grade for every scene: same saturation, same lifted blacks, cool shadows, warm highlights, same curve
    l=(x*LUM).sum(-1,keepdims=True);x=l+(x-l)*.84;x=x*.93+.035;x=x-.22*np.sin(2*np.pi*np.clip(x,0,1))/(2*np.pi)
    sh=np.clip(1-l*2.4,0,1)**1.4;hi=np.clip((l-.5)/.5,0,1)**1.4;return x+sh*SHD+hi*HIL
def finish(x,g):
    x=grade(x);hi=np.clip(x-.90,0,1);x=x+cv2.GaussianBlur(hi,(0,0),14)*.9+cv2.GaussianBlur(hi,(0,0),44)*.5;x=x*VG+np.random.default_rng(g).normal(0,.009,(H,W,1)).astype(np.float32);return np.clip(x*255,0,255).astype(np.uint8)
src,wav,out=sys.argv[1:4];N=503;MISS=[]
def load(tag,g):
    x=cv2.imread(os.path.join(src,tag,f'{g:04d}.jpg'))
    if x is None:MISS.append((tag,g));return np.zeros((H,W,3),np.float32)
    if x.shape[:2]!=(H,W):x=cv2.resize(x,(W,H),interpolation=cv2.INTER_AREA)
    return x.astype(np.float32)/255
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-i',wav,'-t','16.76','-c:v','libx264','-crf','18','-preset','slow','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-movflags','+faststart',out],stdin=subprocess.PIPE)
for g in range(N):
    F=np.zeros((1920,1080,3),np.uint8)
    if g<474:
        i=max(k for k,s in enumerate(SC) if g>=s[1]);x=None
        for k in range(1,len(SC)):
            G=SC[k][1];sp=2 if SC[k][0]=='chn' else 1
            if G-sp<=g<=G+sp:u=(g-(G-sp)+.5)/(2*sp+1);u=u*u*(3-2*u);x=load(SC[k-1][0],g)*(1-u)+load(SC[k][0],g)*u
        if x is None:x=load(SC[i][0],g)
        F[555:1365]=finish(x,g)
    p.stdin.write(F.tobytes())
p.stdin.close();p.wait();print('missing',MISS[:12],len(MISS))
