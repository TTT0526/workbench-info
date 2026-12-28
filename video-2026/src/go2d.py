import comp as K,r2d as R,numpy as np,cv2,sys,subprocess,time
W,H=1080,1920
def final(n):
    t=n/R.OF;im=np.clip(R.shot(n),0,1.2)*255
    sm=cv2.resize(np.clip(im-222,0,50),(W//4,H//4));im=(im+.5*cv2.resize(cv2.GaussianBlur(sm,(0,0),12),(W,H)))*K.vig
    for a,z,L,m in K.CAPS:
        if not(a<=t<z):continue
        if m=='hook':o=1-K.eo((t-z+.25)/.25);dy=0
        else:u=K.eo((t-a)/.35);o=u*(1-K.eo((t-z+.2)/.2));dy=(1-u)*26
        l=L if dy<.3 else cv2.warpAffine(L,np.float32([[1,0,0],[0,1,dy]]),(W,H));im=im*(1-l[...,3:]/255*o)+l[...,:3]*o
    return np.clip(im+K.grain[(n//2)%6]*.7,0,255).astype('uint8')
if __name__=='__main__':
    if sys.argv[1]=='s':
        for n in sys.argv[3:]:
            t=time.time();im=final(int(float(n)*R.OF));cv2.imwrite(f'{sys.argv[2]}/{float(n):06.2f}.jpg',cv2.resize(im,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA));print(n,round(time.time()-t,2))
    else:
        a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
        p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {R.OF} -i - -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -preset medium -crf 12 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 {o}'.split(),stdin=subprocess.PIPE)
        for n in range(a,b):p.stdin.write(final(n).tobytes())
        p.stdin.close();sys.exit(p.wait())
