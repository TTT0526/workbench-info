# the performance and the camera. t in seconds.
TOT=11.3
def shot(t):
    # --- positions
    lift1=float(key(t,[(.25,0),(.9,.36),(1.6,.40),(1.9,.28),(2.2,0)]));lift2=float(key(t,[(6.95,0),(7.45,.60),(7.95,.62),(8.35,0)]));lift=lift1+lift2
    phi=float(key(t,[(.5,0),(1.9,.85),(2.6,.85)]));Rp=rz(phi)
    hug=float(key(t,[(1.85,1),(2.2,0),(6.2,0),(6.75,1),(8.2,1),(8.5,0)]))
    pa=key(t,[(1.9,(-.20,0)),(2.7,(-1.0,-.25)),(4.2,(-1.0,-.25)),(5.1,(-.50,-.02)),(6.3,(-.44,0)),(6.9,(-.30,0)),(8.2,(-.30,0)),(8.9,(-1.0,-.35)),(10.4,(-1.0,-.35)),(11.3,(-.85,-.3))])
    pb=key(t,[(1.9,(.17,0)),(2.4,(.40,.05)),(6.3,(.36,.02)),(6.9,(.18,0)),(8.2,(.18,0)),(8.6,(.40,.03))])
    pa=Rp[:2,:2]@pa;pb=Rp[:2,:2]@pb if t<6 else pb
    ya=float(key(t,[(1.9,pi/2+phi),(2.5,-.15),(4.1,.25),(4.6,pi/2),(8.2,pi/2),(8.75,-.1),(9.7,.1),(10.4,.3),(10.8,-.75)]))
    yb=float(key(t,[(1.9,-pi/2+phi),(2.6,-1.05),(5.0,-1.2),(5.4,-pi/2),(8.3,-pi/2),(9.0,-1.0),(10.4,-.9)]))
    bob=lambda p,ph:.012*math.sin(t*5.2+ph)
    ra=V(pa[0],pa[1],.93*A.k+bob(1,0)-.05*hug+.04*lift2/.6);rb=V(pb[0],pb[1],.91*B.k+lift+bob(1,2)*(lift<.02))
    # --- faces
    shA=float(key(t,[(1.8,0),(2.0,1),(3.3,1),(4.2,.5),(8.0,.4),(8.2,1),(9.6,.9),(10.4,.5)]));laughB=float(key(t,[(2.2,0),(2.8,1),(5.2,.7),(6.9,.6),(7.1,0),(8.3,0),(8.7,1)]))
    mA=max(talk('A',t),.55*shA*(2.62<t<3.4))*1.0;mA=max(mA,.35*(lift2>.3)*(t<8.1));mB=max(talk('B',t),.5*laughB*(.6+.4*math.sin(t*14))*(t<5.2 or t>8.4));mB=max(mB,.8*sm(t,.4,.8)*(t<1.9) if t<.75 else mB)
    # --- hands (L=+sd side, R=-sd side)
    def posed(G,root,yaw,**k):G.pose(root,yaw,**k)
    A.pose(ra,ya,lean=.18*hug-.22*lift2/.6,mouth=0);B.pose(rb,yb)  # first pass for anchors
    fa,sa=A.f,A.sd;bS=B.Sh;bP=B.P
    grab1=[bP+B.u*.30*B.k-B.f*.02+B.sd*s*.13 for s in(-1,1)]              # around the ribs (hug)
    under=[bS-B.u*.10*B.k+B.sd*s*.17*B.k-B.f*.02 for s in(-1,1)]          # under the armpits
    hl=hr=None
    onhead=[A.Hc+A.hs*s*.085+A.hu*.07-A.hf*.02 for s in(1,-1)];out=[A.Sh+sa*s*.50-Z*.12+fa*.28 for s in(1,-1)]
    stop=A.Sh+fa*.52+Z*.02-sa*.10;thumb=A.Sh-sa*.42+Z*.02-fa*.05
    def mix(*wp):
        W_=sum(w for w,_ in wp)
        return None if W_<1e-3 else sum(w*p for w,p in wp)/W_ if W_>=.999 else None
    rel=[A.Sh-A.u*.035*A.k+sa*s*.2*A.w*A.k-A.u*.53*A.k+sa*s*.07 for s in(1,-1)]
    wh=float(key(t,[(2.15,0),(2.6,1),(4.0,1),(4.4,0),(9.6,0),(9.95,1),(10.35,1),(10.6,0)]));wo=float(key(t,[(8.4,0),(8.8,1),(9.55,1),(9.9,0)]));ws=float(key(t,[(4.2,0),(4.5,1),(5.4,1),(5.9,0)]));wt=float(key(t,[(10.4,0),(10.75,1)]))
    side_of=lambda s:(grab1 if t<4 else under)[0 if (B.sd@sa)*s>0 else 1]
    HA=[]
    for i,s in enumerate((1,-1)):
        g=side_of(s) if t<4 else under[i if (B.sd@sa)>0 else 1-i]
        if t<4:g=grab1[1-i]
        reach=float(key(t,[(5.6,0),(6.3,1)])) if t>4 else 1
        w=[(hug if t<4 else max(hug,reach*(t<8.2)),g),(wh,onhead[i]),(wo,out[i]),(ws*(i==1),stop),(wt*(i==1),thumb)];tot=sum(a for a,_ in w)
        HA.append(rel[i] if tot<1e-3 else (sum(a*p for a,p in w)+max(0,1-tot)*rel[i])/max(1,tot))
    # B hands
    relB=[B.Sh-B.u*.57*B.k+B.sd*s*.27*B.k for s in(1,-1)];flail=[B.Sh+B.sd*s*(.40+.05*math.sin(t*17+s))+Z*(.10+.10*math.sin(t*13+s*2))-B.f*.05 for s in(1,-1)];why=[B.Sh+B.sd*s*.36-Z*.22+B.f*.26+Z*.04*math.sin(t*11+s) for s in(1,-1)];chest=[B.Sh-B.u*.16+B.sd*s*.07+B.f*.15 for s in(1,-1)]
    wf=max(sm(t,.35,.7)*(1-sm(t,1.95,2.3)),sm(t,7.0,7.3)*(1-sm(t,8.2,8.5)));ww=float(key(t,[(2.5,0),(3.0,1),(4.3,1),(4.8,.2),(5.2,.3),(5.4,1),(6.2,1),(6.6,0)]));wc=float(key(t,[(8.6,0),(9.0,1),(10.4,1),(10.8,.3)]))
    HB=[]
    for i in(0,1):
        w=[(wf,flail[i]),(ww,why[i]),(wc,chest[i])];tot=sum(a for a,_ in w);HB.append((sum(a*p for a,p in w)+max(0,1-tot)*relB[i])/max(1,tot))
    lookA=(float(key(t,[(2.4,0),(3.3,.0),(3.6,.8),(4.3,0),(9.7,0),(10.0,.8),(10.5,-.6)])),0)
    A.pose(ra,ya,lean=.20*hug*(t<4)+.10*hug*(t>4)-.20*lift2/.6,head=(float(key(t,[(3.3,0),(3.7,.5),(4.2,0),(9.7,0),(10.0,.6),(10.4,0)])),-.10*shA+.25*lift2/.6,0),hl=HA[0],hr=HA[1],mouth=mA,smile=.5*shA+.3,brow=.9*shA+.2,btilt=-.25*shA,look=lookA,wide=.35+.6*shA,sw=t*5)
    B.pose(rb,yb,lean=-.10*(lift>.1)+.05*laughB,roll=.05*math.sin(t*9)*(lift>.1),head=(float(key(t,[(2.6,.3),(5.0,.2),(5.4,0),(8.4,0),(9.0,.4)])),-.12*laughB-.15*(lift2>.3),.04*math.sin(t*7)*laughB),hl=HB[0],hr=HB[1],mouth=mB,smile=.4+.6*laughB,brow=.9*max(wf,.3*laughB),btilt=.2*wf,look=(0,-.3*(lift>.2)),wide=.3+.65*wf-.12*laughB,sw=t*9)
    for G,(p,y),i in zip(EX,EXP,range(9)):
        r=sm(t,2.0,2.5)*(1-sm(t,3.5,4.5))+sm(t,8.1,8.5);G.pose(V(p[0],p[1],.92*G.k+.01*math.sin(t*3+i)),y+.1*math.sin(t*.9+i),head=(.2*math.sin(t*1.3+i),-.05*r,0),mouth=.5*r*(.5+.5*math.sin(t*12+i)),smile=.3+.6*r,brow=.6*r,wide=.3+.4*r,hl=(None if i%2 else G_hand(G,1,r)),hr=(None if not i%2 else G_hand(G,-1,r)))
    # --- camera
    ah,bh=A.Hc,B.Hc;mid=(ra+rb)/2
    C=[(0,   lambda:(bh+Rp@V(-.62,-.42,.02)+V(0,0,-lift1*.25),bh+V(0,0,-.03),19-2.5*sm(t,.2,1.8),.010)),
       (1.9, lambda:(ah+A.hf*.46+V(0,0,-.03)+A.hs*.05,ah+V(0,0,.0),15.5-1.5*sm(t,1.9,2.6),.022)),
       (2.67,lambda:(ah+V(.25,-1.35,-.22),ah+V(0,0,-.16),21+2*sm(t,2.67,3.3),.014)),
       (3.3, lambda:(bh+V(-.25,-.62,.0),bh+V(0,0,-.01),24,.010)),
       (3.75,lambda:(ah+V(.42,-.52,-.04),ah,24,.010)),
       (4.2, lambda:(mid*V(1,1,0)+V(.0,-1.55,1.52),mid*V(1,1,0)+V(0,0,1.46),20+2*sm(t,4.2,5.2),.012)),
       (5.2, lambda:(ah+A.hs*.26-A.hf*.30+V(0,0,.06),bh+V(0,0,-.02),26+3*sm(t,5.2,6.2),.010)),
       (6.2, lambda:(mid*V(1,1,0)+V(.15,-1.25,1.25),mid*V(1,1,0)+V(0,0,1.45),19,.012)),
       (6.9, lambda:(V(.25,-1.55,.95),V(.05,0,1.35+lift2*.75),15.5,.018)),
       (8.1, lambda:(bh+V(-.15,-.60,.02),bh+V(0,0,-.02),19-2*sm(t,8.1,8.7),.022)),
       (8.75,lambda:(ah+V(.22,-1.15,-.25),ah+V(.05,0,-.12),20+2.5*sm(t,8.75,9.7),.013)),
       (9.7, lambda:(bh+V(-.50,-.50,.02),bh,26,.009)),
       (10.05,lambda:(ah+V(.48,-.46,-.05),ah,26,.009)),
       (10.4,lambda:(ah+V(-.15,-.95,-.42),ah+V(0,0,-.06),20+2*sm(t,10.4,11.3),.012)),
       (11.05,lambda:(bh+V(-.35,-.60,.0),bh,24,.010))]
    i=max(j for j,(a,_) in enumerate(C) if t>=a-1e-6);e,tg,ln,sk=C[i][1]();t0=C[i][0];e=e+nz(t,i)*sk*2.2+V(0,0,.0);tg=tg+nz(t+5,i+3)*sk*1.2
    cam.data.lens=ln;look(cam,tuple(e),tuple(tg),float(nz(t,i+9)[0])*.02);bpy.context.view_layer.update()
def G_hand(G,s,r):
    return None if r<.05 else G.P+G.u*.52*G.k+rz(0)@V(0,0,0)+V(0,0,.0)+ (rz(0)@V(0,0,0)) + (V(0,0,.12)*r) + (rz(0)@V(0,0,0)) + G_side(G,s)*.25 - G_f(G)*-.2*r
def G_side(G,s):return getattr(G,'sd',V(1,0,0))*s
def G_f(G):return getattr(G,'f',V(0,-1,0))
