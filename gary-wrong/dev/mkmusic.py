# 把 MP3 压小、调到一样响、剪掉尾巴的空白，存成网页直接能读的小模块。
# 用法：python3 gary-wrong/dev/mkmusic.py 名字 来源.mp3 起点秒 终点秒 输出文件夹…
import sys,subprocess,base64,os
n,src,a,b,*outs=sys.argv[1:];t=f'/tmp/{n}.mp3'
subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',a,'-to',b,'-i',src,'-af','loudnorm=I=-19:TP=-2:LRA=14','-map_metadata','-1','-ar','44100','-ac','2','-c:a','libmp3lame','-b:a','80k',t],check=True)
d=base64.b64encode(open(t,'rb').read()).decode()
for o in outs:open(f'{o}/{n}.js','w').write(f'export const dur={float(b)-float(a):.3f};export default "{d}";\n')
print(n,len(d)//1024,'KB')
