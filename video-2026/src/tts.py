import sherpa_onnx,soundfile as sf,numpy as np,json,sys,glob
B=glob.glob('../tts/kokoro*')[0]
L=["二零二六年，你真正活了几天？","三百六十五颗球，一颗，就是一天。","睡觉，拿走一百二十二颗。","上班和通勤，九十三颗。","吃饭洗澡做家务，六十颗。","剩下九十颗，才是你的。","直到，你拿起手机。","每天三小时，又没了四十六颗。","如果今年，你只陪爸妈吃过二十顿饭，","加起来，还不到一颗。","二零二七年的三百六十五颗，正在落下。","第一颗，你想给谁？"]
c=sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(kokoro=sherpa_onnx.OfflineTtsKokoroModelConfig(model=B+'/model.onnx',voices=B+'/voices.bin',tokens=B+'/tokens.txt',data_dir=B+'/espeak-ng-data',dict_dir=B+'/dict',lexicon=f'{B}/lexicon-us-en.txt,{B}/lexicon-zh.txt'),num_threads=2))
t=sherpa_onnx.OfflineTts(c)
S=glob.glob('../tts/sherpa-onnx-sense*')[0]
r=sherpa_onnx.OfflineRecognizer.from_sense_voice(model=S+'/model.int8.onnx',tokens=S+'/tokens.txt',num_threads=2,use_itn=False)
import os
for sid in map(int,sys.argv[1:]):
    os.makedirs(f'vo{sid}',exist_ok=True);tot=0;txt=[];f0=[]
    for i,l in enumerate(L):
        a=t.generate(l,sid=sid,speed=1.22);x=np.array(a.samples,dtype=np.float32)
        e=np.where(np.abs(x)>.01)[0];x=x[max(0,e[0]-600):e[-1]+1500];sf.write(f'vo{sid}/{i}.wav',x,a.sample_rate);tot+=len(x)/a.sample_rate
        s=r.create_stream();s.accept_waveform(a.sample_rate,x);r.decode_stream(s);txt.append(f'{len(x)/a.sample_rate:.2f}'+s.result.text)
    print(sid,round(tot,1),txt)
