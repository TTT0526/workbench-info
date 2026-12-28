# ras.py - tiny z-buffer rasteriser for thousands of boxes / discs (anti-aliased by the render loop's jitter)
from eng import *
import numba as nb
rgb=lambda c:np.array([skia.ColorGetB(c),skia.ColorGetG(c),skia.ColorGetR(c)],np.float32)
@nb.njit(fastmath=True,cache=True)
def tris(out,dep,P,Z,C,I,ox,oy):                       # P screen xy, Z depth, C colour per triangle, I vertex index
    H,W=dep.shape
    for t in range(len(I)):
        a,b,c=I[t]
        if Z[a]<.1 or Z[b]<.1 or Z[c]<.1:continue
        ax,ay=P[a,0]+ox,P[a,1]+oy;bx,by=P[b,0]+ox,P[b,1]+oy;cx,cy=P[c,0]+ox,P[c,1]+oy
        A=(bx-ax)*(cy-ay)-(cx-ax)*(by-ay)
        if A<=1e-9:continue                             # back faces fall out here
        x0=max(0,int(math.floor(min(ax,bx,cx))));x1=min(W-1,int(max(ax,bx,cx)));y0=max(0,int(math.floor(min(ay,by,cy))));y1=min(H-1,int(max(ay,by,cy)))
        ia,ib,ic=1/Z[a],1/Z[b],1/Z[c]
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                w0=((cx-bx)*(y-by)-(cy-by)*(x-bx))/A;w1=((ax-cx)*(y-cy)-(ay-cy)*(x-cx))/A;w2=1-w0-w1
                if w0>=0 and w1>=0 and w2>=0:
                    iz=w0*ia+w1*ib+w2*ic
                    if iz>dep[y,x]:dep[y,x]=iz;out[y,x,0]=C[t,0];out[y,x,1]=C[t,1];out[y,x,2]=C[t,2]
CU=np.array([[x,y,z] for z in(-.5,.5) for y in(-.5,.5) for x in(-.5,.5)])
FQ=np.array([[0,1,3,2],[5,4,6,7],[4,0,2,6],[1,5,7,3],[4,5,1,0],[2,3,7,6]]) # front(-z) back left right top(-y) bottom
NQ=np.array([[0,0,-1],[0,0,1],[-1,0,0],[1,0,0],[0,-1,0],[0,1,0]],float)
def boxes(out,dep,cam,T,M,S,col,ox,oy,fog=None,bg=None,lit=None):
    """T (n,3) centres, M (n,3,3), S (n,3) sizes, col (n,6,3) or (n,3) BGR per face"""
    n=len(T);V=np.einsum('nij,nkj->nki',M,CU[None]*S[:,None,:])+T[:,None,:];v=(V-cam.e)@cam.R.T;z=v[:,:,2];z_=np.maximum(z,.05);P=np.stack([W/2+cam.f*v[:,:,0]/z_,H/2+cam.f*v[:,:,1]/z_],2)
    N=np.einsum('nij,fj->nfi',M,NQ);L=lit if lit is not None else np.array([-.35,-.80,-.48]);L=L/np.linalg.norm(L);sh=.62+.38*np.clip((N@L)*.75+.25,0,1)
    c=(col if col.ndim==3 else np.repeat(col[:,None,:],6,1))*sh[:,:,None]
    if fog is not None:c=c*(1-fog[:,None,None])+bg*fog[:,None,None]
    b=np.arange(n)[:,None]*8;q=FQ[None]+b[:,:,None];I=np.concatenate([q[:,:,[0,1,2]],q[:,:,[0,2,3]]],1).reshape(-1,3);C=np.concatenate([c,c],1).reshape(-1,3)
    tris(out,dep,P.reshape(-1,2),z.reshape(-1),C.astype(np.float32),I.astype(np.int64),ox,oy)
def rotx(a):c,s=np.cos(a),np.sin(a);o=np.zeros_like(a);return np.stack([np.stack([o+1,o,o],1),np.stack([o,c,-s],1),np.stack([o,s,c],1)],1)
def roty(a):c,s=np.cos(a),np.sin(a);o=np.zeros_like(a);return np.stack([np.stack([c,o,s],1),np.stack([o,o+1,o],1),np.stack([-s,o,c],1)],1)
def bitmap(lines,cols,rows,f='Anton-Regular.ttf',fill=.92,gap=.12,sx=1.0):   # words as a low-res mask
    K=12;m=np.zeros((rows*K,cols*K),np.uint8);L=lines.split('/');w=[LINE(s,.09,f)[1] for s in L];h=min(rows*K*fill/(len(L)+gap*(len(L)-1)),min(cols*K*fill/(q*sx) for q in w));y=(rows*K-h*(len(L)+gap*(len(L)-1)))/2
    for s in L:
        P=[np.int32(np.round((c*h*np.array([sx,1])+np.array([cols*K/2+x*h*sx,y+h/2]))*16)) for ch,x in LINE(s,.09,f)[0] for c in GL(ch,False,f)[0]];cv2.fillPoly(m,P,255,cv2.LINE_AA,4);y+=h*(1+gap)
    return cv2.resize(m,(cols,rows),interpolation=cv2.INTER_AREA)>118
