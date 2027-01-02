# 雕 Gary 的手：手掌、四根手指、大拇指，每根都有关节，能张开、放松、握住东西。
# 先用距离场雕出形状，再变成网格，每个点记住跟着哪几根骨头走。
# 用法：python3 gary-wrong/dev/bake_hand.py   需要 numpy scikit-image fast-simplification
import sys,os,json,base64
import numpy as np
from skimage.measure import marching_cubes
import fast_simplification as fs
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
A=np.array
def su(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b+(a-b)*h-k*h*(1-h)
def smax(a,b,k):return -su(-a,-b,k)
def ss(a,b,x):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def G(x,w):return np.exp(-(x/w)**2)
def ell(p,c,r):q=(p-A(c));k0=np.linalg.norm(q/A(r),axis=-1);k1=np.linalg.norm(q/(A(r)**2),axis=-1);return k0*(k0-1)/np.maximum(k1,1e-9)
def seg(p,a,b):a,b=A(a,float),A(b,float);d=b-a;t=np.clip(((p-a)@d)/(d@d),0,1);return np.linalg.norm(p-a-t[...,None]*d,axis=-1),t
def cone(p,a,b,ra,rb,bulge=None):d,t=seg(p,a,b);r=ra+(rb-ra)*t;r=r+(bulge(t) if bulge else 0);return d-r
def rbox(p,c,h,r):q=np.abs(p-A(c))-A(h)+r;return np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-r
def mir(p):q=p.copy();q[...,0]=np.abs(q[...,0]);return q
# ---------------- 手臂和手（左手，自然下垂：手心朝身体 -x，大拇指朝前 +z） ----------------
WR=0.
F=[(.0400,-.0830,11,.058,.0136),(.0135,-.0870,3.6,.066,.0141),(-.0130,-.0840,-4,.060,.0135),(-.0385,-.0750,-12.5,.046,.0120)]  # z, y, 张开角度, 长, 粗：食 中 无名 小
def fj():
    J=[]
    for z,y,an,l,r in F:
        a=np.radians(an);b=A([.0005,-WR+y,z]);cv=.10;pts=[b];dr=A([0,-np.cos(a),np.sin(a)])
        for k,f in enumerate((.43,.31,.26)):
            th=cv*(k+.3);v=A([-np.sin(th),dr[1]*np.cos(th),dr[2]*np.cos(th)]);pts.append(pts[-1]+v*l*f)
        J.append((pts,r))
    T=[A([-.004,-WR-.018,.032]),A([-.0135,-WR-.049,.0600]),A([-.0180,-WR-.078,.0790]),A([-.0190,-WR-.102,.0880])];return J,T
FJ,TJ=fj()
def finger(p,pts,r0,rs):
    d=None
    for k in range(3):
        b=lambda t,k=k:.0009*(G(t,.16)+G(t-1,.16)*(k<2))-.0004*G(t-.5,.3)
        s=cone(p,pts[k],pts[k+1],r0*rs[k],r0*rs[k+1],b);d=s if d is None else su(d,s,.0025)
    return d
def hand(p):
    x,y,z=p[...,0],p[...,1],p[...,2]
    d=cone(p,(0,.055,0),(0,-.004,0),.0345,.0360);d=su(d,ell(p,(0,.004,0),(.031,.040,.037)),.014)
    h=rbox(p,(.001,-WR-.050,.001),(.0205,.0450,.0510),.0200);h=su(h,rbox(p,(.000,-WR-.020,.000),(.0215,.026,.040),.0200),.014)
    h=su(h,ell(p,(-.0115,-WR-.038,.0300),(.0200,.036,.0220)),.009)    # 拇指根的肉
    h=su(h,ell(p,(-.0105,-WR-.044,-.031),(.0170,.036,.0180)),.009)   # 小指侧的肉
    h=h+.0022*G(z-.004+.25*(y+WR+.05),.010)*G(y+WR+.050,.028)*ss(-.006,-.014,x) # 手心凹
    d=su(d,h,.016)
    for (pts,r) in FJ:
        f=finger(p,pts,r,(1.0,.97,.90,.80));d=su(d,f,.0032)
        d=su(d,ell(p,(pts[0]+A([.0072,.002,0])),(.0100,.0125,.0105)),.006)   # 指节
    t=cone(p,TJ[0],TJ[1],.0195,.0178);t=su(t,cone(p,TJ[1],TJ[2],.0170,.0152,lambda t:-.0008*G(t-.5,.3)),.004);t=su(t,cone(p,TJ[2],TJ[3],.0154,.0130,lambda t:.0008*G(t-.3,.3)),.003);d=su(d,t,.006)
    return d
def frame(a,b,dorsal):
    Y=-(b-a)/np.linalg.norm(b-a);X=dorsal-Y*(dorsal@Y);X/=np.linalg.norm(X);Z=np.cross(X,Y);return [list(np.round(v,5)) for v in (a,X,Y,Z)]
BONES=[frame(A([0,0.,0]),A([0,-1.,0]),A([1.,0,0]))]
for pts,_ in FJ:BONES+=[frame(pts[k],pts[k+1],A([1.,0,0])) for k in range(3)]
TD=A([.62,.05,.62]);BONES+=[frame(TJ[k],TJ[k+1],TD) for k in range(3)]
def w_hand(p):
    n=len(p);W=np.zeros((n,16));W[:,0]=1
    chains=[(pts,r,1+i*3,(.010,.008)) for i,(pts,r) in enumerate(FJ)]+[(TJ,.0170,13,(.016,.010))]
    D=[];
    for pts,r,_,_ in chains:D.append(np.min([seg(p,pts[k],pts[k+1])[0] for k in range(3)],0)-r)
    D=A(D);near=D.argmin(0)
    for i,(pts,r,b,(s0,s1)) in enumerate(chains):
        m=near==i;q=p[m]
        def along(k):a,c=pts[k],pts[k+1];u=(c-a)/np.linalg.norm(c-a);return (q-a)@u
        if i<4:w0=ss(-.008,.009,along(0))
        else:w0=ss(-.012,.020,along(0))*ss(.014,.002,D[i][m])
        w1=ss(-s1*.8,s1*.8,along(1));w2=ss(-s1*.7,s1*.7,along(2));w1=w1*(w0>.5);w2=w2*(w1>.3)
        base=W[m].copy();W[m]=base*(1-w0)[:,None];W[m,b]=0;idx=np.where(m)[0];W[idx,b]+=w0*(1-w1);W[idx,b+1]+=w0*w1*(1-w2);W[idx,b+2]+=w0*w1*w2
    return W
def nails():
    P,N,I,W=[],[],[],[];o=0
    for i,(pts,r) in enumerate([(a,b*.86) for a,b in FJ]+[(TJ,.0139)]):
        a,b=pts[2],pts[3];Y=(b-a)/np.linalg.norm(b-a);X=(TD if i==4 else A([1.,0,0]));X=X-Y*(X@Y);X/=np.linalg.norm(X);Z=np.cross(X,Y);c=a*.18+b*.82+Y*.0015;k,l=(.76,.0078) if i<4 else (.80,.0098);nu,nv=7,7
        for v in range(nv+1):
            for u in range(nu+1):
                s,t=u/nu*2-1,v/nv*2-1;s,t=s*(1-.30*t*t),t*(1-.24*s*s);e=1-.16*max(0,-t)**2;an=s*k*(1-.10*t*t)*1.0;rr=r*1.045+.0006*(1-s**6)*(1-t**6)-.0022*(max(abs(t),abs(s))>.99)
                n=X*np.cos(an)+Z*np.sin(an);P.append(c+Y*(t*l*(1-.18*s*s*(t>0)))+n*rr-X*.0005*0);N.append(n);w=np.zeros(16);w[1+i*3+2]=1;W.append(w)
        for v in range(nv):
            for u in range(nu):q=o+v*(nu+1)+u;f=[[q,q+1,q+nu+1],[q+1,q+nu+2,q+nu+1]];g=P[q+1]-P[q];h=P[q+nu+1]-P[q];I+=f if np.cross(g,h)@N[q]>0 else [[x[0],x[2],x[1]] for x in f]
        o+=(nu+1)*(nv+1)
    return A(P),A(N),A(I),A(W)
# ---------------- 网格 ----------------
def mesh(f,lo,hi,h,target,sharp=1):
    lo,hi=A(lo),A(hi);n=np.ceil((hi-lo)/h).astype(int)+1;ax=[lo[i]+h*np.arange(n[i]) for i in range(3)];V=np.empty(n,'f4')
    for i in range(0,n[0],24):g=np.stack(np.meshgrid(ax[0][i:i+24],ax[1],ax[2],indexing='ij'),-1);V[i:i+24]=f(g)
    P,I,_,_=marching_cubes(V,0,spacing=(h,)*3);P=P+lo;I=I[:,::-1];P,I=fs.simplify(P.astype('f4'),I.astype('i4'),target_count=target,agg=3);P=P.astype('f8')
    def grad(P,e=.0006):return np.stack([(f(P+e*A(d))-f(P-e*A(d)))/(2*e) for d in np.eye(3)],-1)
    for _ in range(2):g=grad(P);P=P-g*(f(P)/np.maximum(1e-6,(g*g).sum(-1)))[:,None]
    N=grad(P,.0012);N/=np.linalg.norm(N,axis=1)[:,None];t=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]);s=(t*N[I[:,0]]).sum(1);I=I if np.median(s)>0 else I[:,::-1];return P,N,I
def pack(nm,P,N,I,W,col=None):
    o=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,o,1);w/=w.sum(1)[:,None];wb=np.round(w*255).astype(int);wb[:,0]+=255-wb.sum(1)
    b=lambda a,t:base64.b64encode(np.asarray(a).astype(t).tobytes()).decode();m=float(np.abs(P).max());print(nm,len(P),'点',len(I),'面')
    return {'m':round(m,6),'p':b(np.round(P/m*32767),'<i2'),'n':b(np.round(N*127),'i1'),'i':b(I,'<u2'),'bi':b(o,'u1'),'bw':b(wb,'u1'),**({'c':b(col,'u1')} if col is not None else {})}
P,N,I=mesh(hand,(-.066,-.175,-.085),(.066,.07,.115),.0021,5200);W=w_hand(P);a,b,c,d=nails();O=pack('hand',np.r_[P,a],np.r_[N,b],np.r_[I,c+len(P)],np.r_[W,d],np.r_[np.zeros(len(P)),np.ones(len(a))]);O['bones']=BONES
open(R+'/garyhand.js','w').write('/* Gary 的手，由 dev/bake_hand.py 产生，不要手改 */\nexport default '+json.dumps(O,separators=(',',':'))+';\n');print(os.path.getsize(R+'/garyhand.js')//1024,'KB')
