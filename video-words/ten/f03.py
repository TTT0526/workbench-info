# 03  HEARTBEAT - one ECG line becomes a landscape of lines; the words are pushed up out of it by the drum
from eng import *
import soundfile as sf
SPB=3600/122;END=32;CUTS=()
BG=hexc('0A2A2B');LN=hexc('BFF3DF');HOT=hexc('FF4F79')
NL=112;NX=460;XS=np.linspace(-1,1,NX)
F_='ArchivoBlack-Regular.ttf'
@lru_cache(None)
def relief(lines,blur=4):                              # word -> height map over the field (-1..1 across, 0..1 deep)
    Wm,Hm=1200,1500;m=np.zeros((Hm,Wm),np.uint8);L=lines.split('/');hs=[min(400,1090/LINE(s,.09,F_)[1]) for s in L];tot=sum(hs)+70*(len(L)-1);y=(Hm-tot)/2
    for s,h in zip(L,hs):
        P=[np.int32(np.round((c*h+np.array([Wm/2+x*h,y+h/2]))*16)) for ch,x in LINE(s,.09,F_)[0] for c in GL(ch,False,F_)[0]];cv2.fillPoly(m,P,255,cv2.LINE_AA,4);y+=h+70
    return cv2.GaussianBlur(m,(0,0),blur).astype(np.float32)/255
@lru_cache(None)
def heart():
    y,x=np.mgrid[1.25:-1.25:1500j,-1.0:1.0:1200j]*np.array([1.05,1.25])[:,None,None];y=y+.12;return cv2.GaussianBlur(((x*x+y*y-1)**3-x*x*y**3<0).astype(np.float32)[:, :],(0,0),16)
def ecg(x):                                            # one beat, x in beats
    g=lambda c,w,a:a*np.exp(-((x-c)/w)**2);return g(-.17,.035,.12)+g(-.035,.012,-.16)+g(0,.016,1.0)+g(.036,.014,-.28)+g(.2,.055,.2)
HITS=np.load('hits3.npy') if os.path.exists('hits3.npy') else np.zeros(int(END*32)+64)
hit=lambda b:float(np.interp(b*32,np.arange(len(HITS)),HITS)) if b>0 else 0.
# (from, words)
WD=[(4,'THIS'),(5,'THIS/IS'),(6,'THIS/IS/YOUR'),(8,None),(12,'100,000'),(14,'BEATS/A DAY'),(16,None),(20,"DON'T"),(21,"DON'T/WASTE"),(22,"DON'T/WASTE/ONE")]
def scene(cv,b):
    cv.clear(BG);op=sm(b,3.2,4.2)*(1-sm(b,27.0,28.6));a=sm(b,4,7)
    pit=.10+op*(.98+.10*sin(b*.33));yaw=op*(.24*sin((b-4)*.22)+.0);cam=orb((0,0,0),8.9-.9*op+.6*sin(b*.2)*op,yaw,pit,op*.05*sin(b*.3),1500)
    hm=None;amp=0
    for i,(t,w) in enumerate(WD):
        if b>=t:
            nxt=WD[i+1][0] if i+1<len(WD) else 27.2;hm=heart() if w is None else relief(w);first=w is None or i==0 or WD[i-1][1] is None or not w.startswith(WD[i-1][1])
            k=eo(b,t,t+.2,3)*(1-ei(b,nxt-.18,nxt,2)*(1 if (i+1>=len(WD) or WD[i+1][1] is None or not WD[i+1][1].startswith(w or '#')) else 0)) if first else 1
            amp=k*(.17+.13*hit(b)+.05*spr((b-t)/2-.02,6,20)) if w is not None else k*(.62+.55*hit(b))
    dep=np.linspace(0,1,NL);YS=1.62*2
    flat=sm(b,28.8,29.6)
    for j in range(NL):
        mid=NL//2;q=dep[j];z=(.5-q)*YS*op*2.05;main=j==mid
        if op<.02 and not main:continue
        y=np.zeros(NX)
        if hm is not None and op>.02:
            row=np.clip(q*1500,0,1499);r0=hm[int(row)];wv=np.interp((XS+1)/2*1199,np.arange(1200),r0);y+=wv*amp*op
            d=np.abs(XS)*1.0+abs(q-.5)*1.4;h_=np.array([hit(b-.55*v) for v in np.linspace(0,1.8,40)]);rp=np.interp(d,np.linspace(0,1.8,40),h_);y+=(.10*rp*np.sin(XS*38+j*1.7)+.015*np.sin(XS*11+j*.6+b))*op*(1-wv*.9)
        if main or op<1:
            t=b-1.05*(1-(XS+1)/2)*3.2 if True else 0;pulse=sum(ecg((t-k)) for k in ((0.6,1.6,2.6,3.6) if b<6 else (28.6,)))
            y+=pulse*1.05*(1-op)*(1-flat)*(1 if main else max(0,1-abs(j-mid)*.03*(1-op)*0))
        X=XS*2.55;P=np.stack([X,-y,np.full(NX,z)],1);s=cam.p(cam.v(P));edge=np.clip((1-abs(XS))/.10,0,1)
        if op>.05:
            path(cv,[np.concatenate([s,[[s[-1,0],s[-1,1]+150],[s[0,0],s[0,1]+150]]])],BG)
        pb=skia.PathBuilder() if hasattr(skia,'PathBuilder') else skia.Path();pb.moveTo(*map(float,s[0]))
        if b<4 or b>28.3:
            k1=NX if b>=3.2 or b>28 else max(2,int(NX*cl(b/.9)))
        else:k1=NX
        for x_,y_ in s[1:k1].tolist():pb.lineTo(x_,y_)
        far=abs(q-.5)*2;hotw=main;c=mixc(LN,BG,.62*max(0,far-.25)/.75*op)
        if hm is not None and op>.3 and not main:
            pass
        if main and (op<.6 or hm is None):c=HOT
        fade=1 if main else op;pt=skia.Paint(Color=mixc(BG,c,fade),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=3.2+(3.8*(1-op) if main else 0),StrokeJoin=skia.Paint.kRound_Join,StrokeCap=skia.Paint.kRound_Cap)
        cv.drawPath(pb.detach() if hasattr(pb,'detach') else pb,pt)
        if hm is not None and op>.3 and wv.max()>.3:
            on=wv>.45;e=np.flatnonzero(np.diff(np.r_[0,on.astype(int),0]));al=min(1,k*1.1)*op;p2=skia.Paint(Color=mixc(BG,mixc(HOT,BG,.30*max(0,far-.4)),al),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=5.2,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join)
            for a_,z_ in zip(e[::2],e[1::2]):
                q_=skia.PathBuilder() if hasattr(skia,'PathBuilder') else skia.Path();g_=s[a_:z_].tolist();q_.moveTo(*g_[0])
                for v_ in g_[1:]:q_.lineTo(*v_)
                cv.drawPath(q_.detach() if hasattr(q_,'detach') else q_,p2)
def sub(b):return 5
if __name__=='__main__':main()
