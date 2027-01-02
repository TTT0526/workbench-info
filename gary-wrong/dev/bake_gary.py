# 把游戏里的正版 Gary（app-src/glb/gary.glb）拆成零件，存成一个小文件 garyparts.js。
# 用法：python3 gary-wrong/dev/bake_gary.py   形状完全照原模型，只把圆的地方切细一点，让轮廓更圆。
import json,struct,base64,os
import numpy as np
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');b=open(R+'/../app-src/glb/gary.glb','rb').read();n=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+n]);B=b[28+n:]
def acc(i):
    a=j['accessors'][i];v=j['bufferViews'][a['bufferView']];k={'VEC3':3,'SCALAR':1}[a['type']];t=np.dtype({5126:'f4',5123:'u2',5125:'u4',5121:'u1',5120:'i1',5122:'i2'}[a['componentType']]);o=v.get('byteOffset',0)+a.get('byteOffset',0);st=v.get('byteStride') or t.itemsize*k
    return np.array([np.frombuffer(B,t,k,o+q*st) for q in range(a['count'])]).astype('f8' if t.kind=='f' or a.get('normalized') else 'i8')
M={m['name']:m['primitives'][0] for m in j['meshes']}
def get(k):
    p=M[k];P=acc(p['attributes']['POSITION']);N=acc(p['attributes']['NORMAL']);N=N/np.maximum(1e-9,np.linalg.norm(N,axis=1))[:,None];return P,N,acc(p['indices']).reshape(-1,3)
def sub(P,N,I,a=.6):# Phong tessellation
    P=list(P);N=list(N);E={};out=[]
    def mid(x,y):
        k=(min(x,y),max(x,y))
        if k not in E:
            m=(P[x]+P[y])/2;q=(m-np.dot(m-P[x],N[x])*N[x]+m-np.dot(m-P[y],N[y])*N[y])/2;nn=N[x]+N[y];nn=nn/max(1e-9,np.linalg.norm(nn));E[k]=len(P);P.append(m*(1-a)+q*a);N.append(nn)
        return E[k]
    for x,y,z in I:
        u,v,w=mid(x,y),mid(y,z),mid(z,x);out+=[[x,u,w],[u,y,v],[w,v,z],[u,v,w]]
    return np.array(P),np.array(N),np.array(out)
O={}
for k,nm,s in [('skull','skull',1),('nose','nose',1),('ew','ew',1),('pupil','pupil',1),('brow','brow',0),('mouth','mouth',1),('must','must',1),('dome','dome',1),('Green tee','tee',1),('Khaki trousers','khaki',1),('Neck','neck',0),('Simple red shoe','shoe',1),('White sole','sole',1),('finger','finger',1)]:
    P,N,I=get(k)
    for _ in range(s):P,N,I=sub(P,N,I)
    m=np.abs(P).max();q=lambda a,t:base64.b64encode(np.asarray(a).astype(t).tobytes()).decode();O[nm]=[float(round(m,6)),q(np.round(P/m*32767),'<i2'),q(np.round(N*127),'i1'),q(I,'<u2')]
    print(nm,len(P),len(I))
open(R+'/garyparts.js','w').write('/* 正版 Gary 的零件，由 dev/bake_gary.py 产生，不要手改 */\nexport default '+json.dumps(O,separators=(',',':'))+';\n');print(os.path.getsize(R+'/garyparts.js'))
if __name__=='__main__':
    P,N,I=get('skull');a=P[(np.abs(P[:,0])<.19)|(np.abs(P[:,1])>.1)];rel=np.stack([a[:,0]/.205,a[:,1]/.215,a[:,2]/.2],1)
    for lo in np.linspace(-.2,.2,9):
        r=a[np.abs(a[:,1]-lo)<.013];print(round(lo,2),len(r),'x',np.abs(r[:,0]).max().round(3) if len(r) else '', 'z',r[:,2].min().round(3) if len(r) else '',r[:,2].max().round(3) if len(r) else '')
    P,N,I=get('must');print('must center verts',(np.abs(P[:,0])<.004).sum());P,N,I=get('dome');lowest=P[P[:,1]<.1];print('dome low',lowest[:6],len(lowest));r=np.hypot(P[:,0],P[:,2]);print(sorted(zip(P[:,1].round(2),r.round(2)))[::40])
