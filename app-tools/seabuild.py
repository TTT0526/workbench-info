"""主游戏「橘子海大冒险」：角色引擎跟大乱斗同一套，加上 app-src/gary-sea 的各个部分，拼成一个 game.js。"""
import os
import cardsbuild
PARTS=['core','look7','solid','world','data','more1','hero','mobs','story','sail','race','hoop','shot','dice','home','more2','more3','more4','more5','more6','more7','more8','more9','phys7','main']
def build(out):
    e=cardsbuild.engine()
    a='T.AnimationUtils.subclip(all,n,CLIP[n][0],CLIP[n][1]+1,30)';assert e.count(a)==1;e=e.replace(a,'lp7('+a+',n)')+'\n'+open('app-src/gary-sea/loop7.js',encoding='utf-8').read()+'\n';os.remove(out+'/loop7.js')
    # 不同身材：手臂、手掌、腿、鞋子的粗细可以每个角色自己定（OF[k].lm）
    for a,b in [('multiplyScalar(1.34)','multiplyScalar(LM[3])'),('(v.x-x)*1.36;v.z*=1.24','(v.x-x)*LM[2];v.z*=LM[2]*.912'),('multiplyScalar(1.22);v.copy','multiplyScalar(LM[1]);v.copy'),('multiplyScalar(1.3);v.copy','multiplyScalar(LM[0]);v.copy'),('const Z_=OF[k].b,','const LM=OF[k].lm||[1.3,1.22,1.36,1.34],Z_=OF[k].b,')]:
        assert e.count(a)==1,(a,e.count(a));e=e.replace(a,b)
    g=e+'\n(()=>{\n'+open('app-src/score.js',encoding='utf-8').read().replace('export function','function')+'\n'
    for p in PARTS:
        g+=open(f'app-src/gary-sea/{p}.js',encoding='utf-8').read()+'\n';os.remove(f'{out}/{p}.js')
    open(out+'/game.js','w',encoding='utf-8').write(g+'\n})();\n')
