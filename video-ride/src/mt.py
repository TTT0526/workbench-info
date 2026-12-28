import onnxruntime as ort,cv2,numpy as np,glob,os,sys
d=sys.argv[1];so=ort.SessionOptions();so.intra_op_num_threads=3;s=ort.InferenceSession('rvm.onnx',so);F=sorted(glob.glob(f'pl/{d}/*.jpg'));os.makedirs(f'pl/{d}_m',exist_ok=True)
r=[np.zeros((1,1,1,1),np.float32)]*4;f0=None
for k,f in enumerate([F[0]]*6+F):
    x=cv2.imread(f);h,w=x.shape[:2];y=cv2.resize(x,(1280,round(1280*h/w)),interpolation=3).astype(np.float32)/255
    if d in('det','fin','aim'):y=np.clip(y*2.2,0,1)**.55
    o=s.run(None,{'src':y[...,::-1].transpose(2,0,1)[None].copy(),'r1i':r[0],'r2i':r[1],'r3i':r[2],'r4i':r[3],'downsample_ratio':np.array([.4],np.float32)});r=o[2:]
    if k>=6:cv2.imwrite(f'pl/{d}_m/'+os.path.basename(f)[:-4]+'.png',(o[1][0,0]*255).astype(np.uint8))
