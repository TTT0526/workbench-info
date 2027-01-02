# 把裤子做成一整块：臀和两条裤腿的形状照旧，只把接缝融掉。每个点记住跟着哪几段腿走。
# 用法：python3 gary-wrong/dev/bake_pants.py
import re,json,os,sys
import numpy as np
H=os.path.dirname(os.path.abspath(__file__));src=open(H+'/bake_hand.py').read();src=src[:src.index('# ---------------- 手臂和手')]+src[src.index('# ---------------- 网格'):src.index("P,N,I=mesh(hand")]
exec(compile(src.replace('__file__',repr(H+'/bake_hand.py')),'h','exec'))
LEG=float(re.search(r'LEG=([.\d]+)',open(R+'/gary.js').read())[1])
HY=.36+LEG;TOP=A([.122,HY+.06,.002]);BOT=A([.13,.14,-.006]);B4=[.14,.40,.66,.90]     # 每条腿四段骨头在哪
RR=[(0,.133),(.22,.133),(.32,.128),(.45,.119),(.6,.111),(.74,.1055),(.79,.104)]
def pants(p):
    q=mir(p);d,t=seg(q,TOP,BOT);ax=(BOT-TOP);L=np.linalg.norm(ax);ax=ax/L;u=((q-TOP)@ax)/L
    r=np.interp(t,[a for a,_ in RR],[b for _,b in RR]);leg=np.where(u<1,d-r,d-r)
    seat=ell(p,(0,LEG+.392,.012),(.2585,.098,.203));d=su(seat,leg,.050);d=su(d,ell(p,(0,LEG+.345,.012),(.085,.055,.12)),.05)
    cuff=ss(.800,.812,u);d=d-.0062*cuff                       # 反折的裤脚
    d=smax(d,(u-.985)*L,.008);return smax(d,p[...,1]-(LEG+.475),.01)
def weights(p):
    q=mir(p);ax=BOT-TOP;u=((q-TOP)@ax)/(ax@ax);W=np.zeros((len(p),9));s=ss(-.030,.030,p[:,0]);y=p[:,1]-LEG
    leg=ss(.43,.285,y+.10*np.maximum(0,-(p[:,2]-.01))*0);w4=np.zeros((len(p),4));k=np.interp(u,B4,[0,1,2,3]);i=np.minimum(k.astype(int),2);f=k-i;f=f*f*(3-2*f);n=np.arange(len(p));w4[n,i]=1-f;w4[n,i+1]=f
    W[:,0]=1-leg;W[:,1:5]=w4*(leg*s)[:,None];W[:,5:9]=w4*(leg*(1-s))[:,None];return W
P,N,I=mesh(pants,(-.29,.11,-.22),(.29,LEG+.50,.25),.0055,7000);O=pack('pants',P,N,I,weights(P));O['top']=list(TOP);O['bot']=list(BOT);O['u']=B4
open(R+'/garypants.js','w').write('/* Gary 的裤子，由 dev/bake_pants.py 产生，不要手改 */\nexport default '+json.dumps(O,separators=(',',':'))+';\n');print(os.path.getsize(R+'/garypants.js')//1024,'KB')
