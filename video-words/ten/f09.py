# 09  TOO MUCH - real physics: everything on your mind falls on top of you, until the floor opens
from eng import *
P_.FONT='Anton-Regular.ttf';SPB=36;END=35;CUTS=(28.0,)
YE=hexc('FFCE1F');INK=hexc('17151C');P_.DARK=hexc('2A1A08');P_.LITE=.32;P_.LIGHT=hexc('FFF3C9');P_.SIDE=(.42,.2);CR=hexc('F4F9F4');BL=hexc('A9D6E5')
COL=[hexc(c) for c in('17151C','F2433D','2B59FF','FFFFFF','FF7A1A','0E8F6E')]
W1=['EMAILS','BILLS','WORK','NEWS','RENT','CALLS','TAXES','LAUNDRY','TRAFFIC','DEADLINES','MEETINGS','GROCERIES','MESSAGES','INSURANCE','PASSWORDS','UPDATES','DISHES','ALARMS','GYM','DEBT']
HW,FLR=2.75,4.65                                       # half width of the shaft, floor
def simulate():
    import pymunk
    sp=pymunk.Space();sp.gravity=(0,26);sp.iterations=40;sp.sleep_time_threshold=.6;st=sp.static_body
    fl=pymunk.Segment(st,(-12,FLR+.5),(12,FLR+.5),.5);wl=pymunk.Segment(st,(-HW-.5,-60),(-HW-.5,FLR+30),.5);wr=pymunk.Segment(st,(HW+.5,-60),(HW+.5,FLR+30),.5)
    for s in(fl,wl,wr):s.friction=.75;s.elasticity=.08;sp.add(s)
    r=random.Random(12);B=[];T=[];t=[1,2,3,4,5,5.5,6,6.5,7,7.5];t+=[8+.5*k for k in range(20)]
    for k,tb in enumerate(t):
        w=W1[k%len(W1)];h=r.uniform(.72,1.0) if k<10 else r.uniform(.50,.92);wd=LINE(w)[1]*h
        if wd>3.6:h*=3.6/wd;wd=3.6
        T.append((tb,w,h,wd,k%len(COL),r.uniform(-1,1),r.uniform(-.5,.5)))
    T.append((20.0,'TOO MUCH',1.25,LINE('TOO MUCH')[1]*1.25,1,0,0));log=[];hits=[];cur=[0.]
    def post(arb,space,data):
        if arb.is_first_contact and arb.total_impulse.length>2.2:hits.append((cur[0],arb.total_impulse.length))
    try:sp.on_collision(None,None,post_solve=post)
    except Exception:
        h_=sp.add_default_collision_handler();h_.post_solve=lambda a,s,d:post(a,s,d)
    dt=1/240;op=False;n=int(35*36*4);i=0
    for k in range(n):
        b=k/(36*4);cur[0]=b
        while i<len(T) and b>=T[i][0]-.42:             # released early enough to land on the beat (first ones)
            tb,w,h,wd,c,x,a=T[i];m=wd*h*(1 if w!='TOO MUCH' else 6);bd=pymunk.Body(m,pymunk.moment_for_box(m,(wd,h)));top=min([q.position.y for q in B]+[FLR]) if B else FLR;bd.position=(x*max(0,HW-wd/2-.05),min(-6.2,top-4.5));bd.angle=a if w!='TOO MUCH' else -.05;bd.velocity=(0,12)
            s=pymunk.Poly.create_box(bd,(wd,h),.02);s.friction=.7;s.elasticity=.10;sp.add(bd,s);B.append(bd);i+=1
        if b>=24.5 and not op:
            op=True;sp.remove(fl)
            for q in B:q.activate()
        if b>=26.0 and op is True:
            op=2;sp.remove(wl,wr)
            for q in B:q.activate()
        sp.step(dt)
        if k%4==0:log.append([(q.position.x,q.position.y,q.angle) for q in B])
    n2=len(T);A=np.full((len(log),n2,3),np.nan)
    for f,l in enumerate(log):
        for j,v in enumerate(l):A[f,j]=v
    return T,A,hits
@lru_cache(None)
def data():
    import pickle
    if not os.path.exists('pile.pkl'):pickle.dump(simulate(),open('pile.pkl','wb'))
    return pickle.load(open('pile.pkl','rb'))
from scipy.interpolate import PchipInterpolator
CY=PchipInterpolator([0,7,10,13,16,18.5,20.4,24],[0,0,-1.6,-4.2,-6.0,-7.3,-9.3,-9.6])
def scene(cv,b):
    if b>=28:                                          # breathe
        cv.clear(BL);u=eo(b,28,30.5,3);br=.5-.5*cos((b-28)*pi/3.5);cam=orb((0,0,0),11.6-.8*br,.10*sin((b-28)*.5),.05);draw(cv,cam,text('BREATHE.',I3,(0,0,0),1.02+.08*br,.36,CR,gap=.05+.10*br,bg=BL,fog=1-sm(b,28.1,29.2)));return
    T,A,hits=data();f=b*36;i=min(len(A)-2,int(f));u=f-i;q=A[i]*(1-u)+A[i+1]*u;q=np.where(np.isnan(q),A[i+1],q);sk=sum(min(.09,p*.0028)*spr((b-t)/1.67,9,55) for t,p in hits if 0<=b-t<.8);sk=max(-.12,min(.12,sk))
    full=sm(b,12,21);cv.clear(mixc(YE,hexc('FF9A1F'),full*(1-sm(b,24.4,25.2))));cy=float(CY(min(b,24)));cam=orb((0,cy+sk,0),10.9+.5*sin(b*.2),.16*sin(b*.21+.4),-.05+.07*sin(b*.17),.012*sin(b*.6));I=[]
    for (tb,w,h,wd,c,_,_),p in zip(T,q):
        if np.isnan(p[0]) or p[1]>cy+8 or p[1]<cy-9:continue
        big=w=='TOO MUCH';M=RZ(p[2]);d=.55 if not big else 1.1;I+=text(w,M,(p[0],p[1],0 if not big else -.35),h*.94,d,COL[c] if not big else COL[1],bg=YE)
    draw(cv,cam,I)
def sub(b):return 4 if b>=28 else 7
if __name__=='__main__':main()
