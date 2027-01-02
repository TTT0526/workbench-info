"""把画面上用到的字挑出来，做成小字体 font.woff2（ZCOOL KuaiLe，OFL 授权）。改了文字就跑一次。"""
import os,re,urllib.parse,urllib.request,glob
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
t=''.join(open(f,encoding='utf8').read() for f in ['main.js','game.js','index.html']+glob.glob('tasks/*.js')+glob.glob('outcomes/*.js'))
t=re.sub(r'/\*.*?\*/','',t,flags=re.S)
ch=''.join(sorted(set(re.findall(r'[\u3000-\u9fff\uff00-\uffef—×]',t))|set(map(chr,range(32,127)))))
u='https://fonts.googleapis.com/css2?family=ZCOOL+KuaiLe&text='+urllib.parse.quote(ch)
css=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'})).read().decode()
b=urllib.request.urlopen(re.search(r'url\((.*?)\)',css).group(1)).read();open('font.woff2','wb').write(b);print(len(ch),'字',len(b),'bytes')
