"""主游戏「橘子海大冒险」：角色引擎跟大乱斗同一套，加上 app-src/gary-sea 的各个部分，拼成一个 game.js。"""
import os
import cardsbuild
PARTS=['core','world','data','more1','hero','mobs','story','sail','race','hoop','shot','dice','home','more2','more3','more4','more5','main']
def build(out):
    g=cardsbuild.engine()+'\n(()=>{\n'
    for p in PARTS:
        g+=open(f'app-src/gary-sea/{p}.js',encoding='utf-8').read()+'\n';os.remove(f'{out}/{p}.js')
    open(out+'/game.js','w',encoding='utf-8').write(g+'\n})();\n')
