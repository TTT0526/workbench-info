# 由朋友版（gary-run）生成公开版（gary）：拿掉不能公开的角色和套装，用单独的存档。
import shutil,os,re
src,dst='gary-run','gary'
os.makedirs(dst,exist_ok=True)
skip={'ballball.glb','xiaoliu.glb','classic.html','clips.json'}
for f in os.listdir(src):
    if f in skip or f in('index.html','sw.js'):continue
    shutil.copy2(os.path.join(src,f),os.path.join(dst,f))
s=open(src+'/index.html',encoding='utf-8').read()
assert s.count('const PUB=false;')==1
s=s.replace('const PUB=false;','const PUB=true;').replace('g3save','gpsave').replace('g3best','gpbest')
open(dst+'/index.html','w',encoding='utf-8').write(s)
w=open(src+'/sw.js',encoding='utf-8').read().replace('gary-run-v','gary-pub-v').replace("'ballball.glb','xiaoliu.glb',",'')
assert 'ballball' not in w
open(dst+'/sw.js','w',encoding='utf-8').write(w)
print('ok')
