"""三选一大乱斗：角色引擎从自走棋原稿里切出来，加上 rules.js、main.js，拼成一个 game.js。"""
import re
def engine():
    s=open('gary-chess/index.html',encoding='utf-8').read();i=s.index('<script type="module">')+22;s=s[i:s.index('</script>',i)]
    a=s[:s.index('/* ---------- 规则：不碰画面')];p=s[s.index('const PC=['):];p=p[:p.index('\n',p.index('const PO='))]
    m=s[s.index('/* ---------- 棋子：角色穿上造型'):];m=m[:m.index('\n',m.index('const CHM='))]
    def rp(t,x,y):
        assert t.count(x)==1,(x[:60],t.count(x));return t.replace(x,y)
    a,n=re.subn(r"MUS\.tick\('chess'[^\n]*\n","window.mTick(MUS)}\n",a);assert n==1
    a=a.replace("'gqm'","'gcm'");a=rp(a,'o.material.color.setHex(0x9b9ba2)','o.material.color.setHex(0x1fa7b8)')
    m=rp(m,"col:{shirt:0xf4f6fa,shoe:0xf4f6fa},f(t){t.bib(0x31405e,0x253250);","col:{shirt:0x7a3fd0,shoe:0xffd23a},f(t){");m=rp(m,'SP(.66,0xf08030,.6)','SP(.66,0xc9d6ff,.12)')
    return (a+"\nlet st='load',paused=false;\n"+p+'\n'+m).replace('背带裤小子','街舞小子').replace('🏀','🪩')
def build(out):
    R=lambda f:open('app-src/gary-cards/'+f,encoding='utf-8').read()
    r=R('rules.js');r=r[:r.index('export{')].replace('const mk0=o=>','const mk_=mk,mkB=o=>').replace('const B=mk(o);B.pj_=[]','const B=mk_(o);B.pj_=[]')
    g=engine()+'\n(()=>{\n'+r+'\n'+R('main.js').replace('B=mk({a:','B=mkB({a:')+'\n})();\n'
    open(out+'/game.js','w',encoding='utf-8').write(g)
    import os
    for f in('main.js','rules.js'):os.remove(out+'/'+f)
