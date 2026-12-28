import subprocess,sys,numpy as np,os
SR=22050
for a in sys.argv[1:]:
    i,b=a.split(':');b=float(b);p=[d+f'/{i}.mp3' for d in('../v7/mus/t','../v8/s3/mu','../v11/mu') if os.path.exists(d+f'/{i}.mp3')][0]
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-t','100','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32);h=110
    n=len(x)//h;F=np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(np.pad(x,(0,441)),441)[::h][:n]*np.hanning(441),axis=1));L=np.log1p(40*F);d=np.maximum(np.diff(L,axis=0),0).sum(1);d=np.r_[0,d];fr=SR/h;best=(0,)
    for q in np.arange(b-.6,b+.61,.05):
        P=60/q*fr
        for o in np.arange(0,P,2):
            k=(o+np.arange(int((n-o-2)/P))*P).astype(int);v=np.maximum(d[k],np.maximum(d[k-1],d[np.minimum(k+1,n-1)])).mean()
            if v>best[0]:best=(v,q,o/fr)
    v,q,o=best;P=60/q;K=int((len(x)/SR-o)/P);lv=[int(20*np.log10(np.sqrt((x[int((o+k*P)*SR):int((o+(k+4)*P)*SR)]**2).mean())+1e-5)) for k in range(0,K-4,4)]
    print(i,p,'bpm %.2f P0 %.3f sharp %.1f'%(q,o,v/d.mean()),'dB/4beats',lv)
