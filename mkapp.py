# 生成商业版 app/。2.0 起每个游戏都是 app-src/ 里独立的源文件，直接改源文件就好，不再用补丁。
# 原本的八个文件夹（朋友测试用）只读：只从里面拿 3D 模型和图标，网页本身一个字都不碰。
import os,sys,shutil,json
OUT='app';VER=17
GAMES=['gary','gary-party','gary-stall','gary-zombie','gary-ball','gary-chess','gary-gate','gary-top','gary-cards','gary-sea','gary-fruit']
R=lambda f:open(f,encoding='utf-8').read()
def W(f,s):
    os.makedirs(os.path.dirname(f),exist_ok=True);open(f,'w',encoding='utf-8').write(s)
if os.path.isdir(OUT):shutil.rmtree(OUT)
# 素材（模型、three.js、图标）从原本的文件夹来
for g in ['gary','gary-stall','gary-zombie','gary-ball','gary-chess','gary-gate']:
    shutil.copytree(g,f'{OUT}/{g}',ignore=shutil.ignore_patterns('sw.js','manifest.json','index.html','how.js','acct.js','music.js'))
# 商业版自己的源文件盖上去
SKIP={'firebase-rules.json','glb'}
for f in sorted(os.listdir('app-src')):
    if f in SKIP:continue
    if os.path.isdir('app-src/'+f):shutil.copytree('app-src/'+f,OUT+'/'+f,dirs_exist_ok=True,ignore=shutil.ignore_patterns('tools','cover.jpg'))
    else:shutil.copy2('app-src/'+f,OUT+'/'+f)
# 减过面的角色模型：轮廓一样，手机少算六成
for f in os.listdir('app-src/glb'):shutil.copy2('app-src/glb/'+f,f'{OUT}/gary/{f}')
# 橘子海先收起来：game.js 是拼好的成品，分开的小文件留在 app-src/gary-sea 里不发布
for f in os.listdir(OUT+'/gary-sea'):
    if f.endswith('.js') and f!='game.js':os.remove(f'{OUT}/gary-sea/{f}')
for g in GAMES:assert os.path.isfile(f'{OUT}/{g}/index.html'),g
# 离线：先存首页和共用文件，其他的在背景慢慢存
F=[]
for d,_,fs in os.walk(OUT):
    for f in fs:F.append(os.path.relpath(os.path.join(d,f),OUT).replace(os.sep,'/'))
F.sort();core=[f for f in F if '/' not in f or f.startswith('ui/') or f.startswith('av/') or f.startswith('gary/') and f not in('gary/xiaoliu.glb','gary/ballball.glb')]
W(f'{OUT}/sw.js',R('app-src/sw.js').replace('__V__',str(VER)).replace('__CORE__',json.dumps(['./','gary/']+[f for f in core if f!='sw.js' and not f.endswith('index.html')])).replace('__REST__',json.dumps([f for f in F if f not in core and not f.endswith('/index.html')]+[g+'/' for g in GAMES if g!='gary'])))
print('ok',len(F),'个文件')
