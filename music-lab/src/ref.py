# measure professional reference tracks: long-term spectrum (1/3 oct), crest, low-end share, punch
import subprocess,numpy as np,scipy.signal as ss,glob,json,sys
from multiprocessing import Pool
SR=48000;FC=1000*2**(np.arange(-17,13)/3)   # 20Hz..16k
def load(p,t0=20,d=40):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(t0),'-t',str(d),'-i',p,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float);return x
def meas(x):
    m=x.mean(1);f,P=ss.welch(m,SR,nperseg=16384);B=np.array([P[(f>=c/2**(1/6))&(f<c*2**(1/6))].sum() for c in FC]);B=10*np.log10(B/B.sum()+1e-12)
    rms=np.sqrt((m**2).mean());crest=20*np.log10(abs(m).max()/rms)
    e=np.sqrt(ss.sosfilt(ss.butter(2,8,fs=SR/480,output='sos'),(m[:len(m)//480*480].reshape(-1,480)**2).mean(1)).clip(0));
    w=np.sqrt((m[:len(m)//480*480].reshape(-1,480)**2).mean(1));punch=20*np.log10(np.percentile(w,97)/(np.percentile(w,50)+1e-9))
    s=(x[:,0]-x[:,1])/2;width=20*np.log10(np.sqrt((s**2).mean())/(rms+1e-9)+1e-9)
    lo=ss.sosfilt(ss.butter(4,110,fs=SR,output='sos'),m);low=10*np.log10((lo**2).mean()/(m**2).mean())
    return dict(B=B.tolist(),crest=crest,punch=punch,width=width,low=low)
def go(p):
    try:
        x=load(p)
        if len(x)<SR*20:return None
        return meas(x)
    except Exception as e:return None
if __name__=='__main__':
    F=sorted(glob.glob('../v7/mus/t/*.mp3')+glob.glob('../v8/s3/mu/*.mp3')+glob.glob('../v11/mu/*.mp3'))
    with Pool(4) as p:R=[r for r in p.map(go,F) if r]
    B=np.array([r['B'] for r in R]);out=dict(fc=FC.tolist(),B=np.median(B,0).tolist(),Bsd=B.std(0).tolist(),**{k:[float(np.percentile([r[k] for r in R],q)) for q in(25,50,75)] for k in('crest','punch','width','low')})
    json.dump(out,open('ref.json','w'));print(len(R),{k:np.round(out[k],1).tolist() for k in('crest','punch','width','low')});print(np.round(out['B'],1).tolist())
