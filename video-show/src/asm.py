# assemble: 4:3 frames (1080x810) -> 1080x1920 with black bars, black tail, mux with FUNK 130
import sys,os,subprocess,cv2,numpy as np
src,wav,out=sys.argv[1:4];N=505;p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-i',wav,'-t','16.76','-c:v','libx264','-crf','15','-preset','slow','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-movflags','+faststart',out],stdin=subprocess.PIPE)
miss=[]
for g in range(N):
    f=os.path.join(src,f'{g:04d}.jpg');F=np.zeros((1920,1080,3),np.uint8)
    if os.path.exists(f):
        x=cv2.imread(f)
        if x.shape[:2]!=(810,1080):x=cv2.resize(x,(1080,810),interpolation=cv2.INTER_AREA)
        F[555:1365]=x
    elif g<474:miss.append(g)
    p.stdin.write(F.tobytes())
p.stdin.close();p.wait();print('missing',miss[:20],len(miss))
