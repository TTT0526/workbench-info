# 10  LET IT GO - words poured out of syrup: they drip, lose their shape and flow into the next one
from eng import *
SPB=3600/95;END=33;CUTS=()
BG=np.array([0xD9,0xC4,0xFF],np.float32)               # BGR : pale pink
rg=lambda h:np.array([int(h[4:],16),int(h[2:4],16),int(h[:2],16)],np.float32)
BG=rg('FFD9CF');G1=rg('D4145A');G2=rg('8E0B47');HI=rg('FF6E9C');F_='ArchivoBlack-Regular.ttf';w_,h_=540,960
@lru_cache(None)
def mask(lines):
    m=np.zeros((h_,w_),np.uint8);L=lines.split('/');hs=[min(150,430/LINE(s,.09,F_)[1]) for s in L];g=40;y=(h_-sum(hs)-g*(len(L)-1))/2
    for s,h in zip(L,hs):
        P=[np.int32(np.round((c*h+np.array([w_/2+x*h,y+h/2]))*16)) for ch,x in LINE(s,.09,F_)[0] for c in GL(ch,False,F_)[0]];cv2.fillPoly(m,P,255,cv2.LINE_AA,4);y+=h+g
    return m.astype(np.float32)/255
SC=[(0,'HOLD/ON'),(6,'TOO/TIGHT'),(12,'AND IT/HURTS'),(19,'LET/IT/GO')]
r=np.random.default_rng(8)
@lru_cache(None)
def drips(k):
    m=mask(SC[k][1]);col=[x for x in range(12,w_-12,9) if m[:,x].max()>.5];rr=np.random.default_rng(20+k);D=[]
    for x in col:
        if rr.random()<.62:y=np.flatnonzero(m[:,x]>.5).max();D.append((x+rr.uniform(-3,3),y,rr.uniform(5,11),rr.uniform(0,1.6),rr.uniform(.7,1.5)))
    return D
YY,XX=np.mgrid[0:h_,0:w_].astype(np.float32)
def warp(m,amt,ph):                                    # sagging: columns slide down by different amounts
    a=np.interp(np.arange(w_),np.arange(0,w_+60,60),np.random.default_rng(int(ph*10)).uniform(.35,1.0,len(range(0,w_+60,60))));a=cv2.GaussianBlur(a.astype(np.float32).reshape(1,-1),(0,0),14).ravel()
    return cv2.remap(m,XX,YY-amt*a[None,:],cv2.INTER_LINEAR,borderValue=0)
def field(b):
    f=np.zeros((h_,w_),np.float32)
    for k,(t0,w) in enumerate(SC):
        t1=SC[k+1][0] if k+1<len(SC) else 26.5;last=k+1==len(SC)
        if not t0-1.5<b<t1+5:continue
        m=mask(w);inn=1 if k==0 else sm(b,t0-.7,t0+.9);out=max(0,b-t1+1.6)
        if out>0:m=warp(m,46*out**2.7,k+1)*max(0,1-max(0,out-2.5)*4)
        if inn<1:                                      # rises out of the pool as a swelling blur
            m=cv2.GaussianBlur(m,(0,0),1+34*(1-inn))*(.25+.75*inn)*1.0
        f=np.maximum(f,m)
        if out<=0 and b<t0+.2:continue
        for x,y,rd,dl,sp in drips(k):                  # drops hang, stretch, let go
            tt=(b-(t1-(4.0 if not last else 3.6))-dl)*sp
            if tt<=0 or b<t0+.6:continue
            L=min(70,18*tt**1.5);yb=y+L;pin=rd*(1 if tt<2.2 else max(0,1-(tt-2.2)*1.4))
            if tt>2.0:yb+=150*(tt-2.0)**2
            if yb>h_+40:continue
            top=(int(x*8),int((y-8)*8))
            if pin>1 and out<1.7:cv2.line(f,(int(x),int(y-8)),(int(x),int(min(yb,y+90))),1.0,max(1,int(pin)),cv2.LINE_AA)
            cv2.circle(f,(int(x*16),int(yb*16)),int(rd*(1.0+.15*min(tt,2))*16),1.0,-1,cv2.LINE_AA,4)
    return f
def pool(b):                                           # level of the syrup at the bottom of the frame
    lv=np.interp(b,[0,4,8,14,20,26,29.5,33],[20,26,90,150,205,205,1100,1100]);return lv
def render(b,ox,oy):
    f=field(b);lv=pool(b);sw=min(1,lv/60);edge=h_-lv-6*sw*np.sin(XX[0]*.018+b*1.7)-4*sw*np.sin(XX[0]*.041-b*2.3);f=np.maximum(f,np.clip((YY-edge[None,:])/6+.5,0,1))
    g=cv2.GaussianBlur(f,(0,0),3.6);g=cv2.resize(g,(W,H),interpolation=cv2.INTER_CUBIC);cl_=lambda x:np.clip(x,0,1)
    M_=np.float32([[1,0,ox],[0,1,oy]]);a=cl_((g-.47)*16)
    # thickness: the same shape pushed back and down, darker with depth
    out=np.empty((H,W,3),np.float32);out[:]=BG
    sh=cv2.GaussianBlur(cv2.warpAffine(a,np.float32([[1,0,34],[0,1,60]]),(W,H),borderMode=cv2.BORDER_REPLICATE),(0,0),16);out*=(1-.16*sh)[:,:,None]
    side=a.copy()
    for k in range(1,14):side=np.maximum(side,cv2.warpAffine(a,np.float32([[1,0,k*1.1],[0,1,k*2.4]]),(W,H),borderMode=cv2.BORDER_REPLICATE))
    out=out*(1-side[:,:,None])+G2*side[:,:,None];out=out*(1-a[:,:,None])+G1*a[:,:,None]
    e=a*(1-cl_((cv2.warpAffine(g,np.float32([[1,0,7],[0,1,10]]),(W,H),borderMode=cv2.BORDER_REPLICATE)-.55)*16))*cl_((g-.52)*14);hl=cv2.GaussianBlur(e,(0,0),1.2);out=out*(1-hl[:,:,None]*.85)+HI*hl[:,:,None]*.85
    return np.clip(out,0,255).astype(np.uint8)
def sub(b):return 3
if __name__=='__main__':main()
