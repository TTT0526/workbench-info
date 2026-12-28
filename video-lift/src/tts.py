import sherpa_onnx,soundfile as sf,numpy as np,glob,json
B=glob.glob('../tts/kokoro*')[0]
c=sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(kokoro=sherpa_onnx.OfflineTtsKokoroModelConfig(model=B+'/model.onnx',voices=B+'/voices.bin',tokens=B+'/tokens.txt',data_dir=B+'/espeak-ng-data',dict_dir=B+'/dict',lexicon=f'{B}/lexicon-us-en.txt,{B}/lexicon-zh.txt'),num_threads=4))
t=sherpa_onnx.OfflineTts(c)
L={'a1':"No way!!",'a2':"Wait, wait. Hold still.",'b1':"Why would you do that?!",'a3':"Don't move.",'a4':"Are you kidding me?!",'a5':"He's lighter than my backpack!",'b2':"Bro, put me down!"}
D={}
for k,l in L.items():
    for sid in ((14,17,12) if k[0]=='a' else (18,15,16)):
        a=t.generate(l,sid=sid,speed=1.25);x=np.array(a.samples,dtype=np.float32);e=np.where(np.abs(x)>.012)[0];x=x[max(0,e[0]-300):e[-1]+1200];sf.write(f'vo/{k}_{sid}.wav',x,a.sample_rate);D[f'{k}_{sid}']=round(len(x)/a.sample_rate,2)
print(a.sample_rate,D)
