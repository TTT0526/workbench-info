BPM=120;TOT=16.9;MUS='../v11/mu/808.mp3';P0=.489;MBPM=120
exec(open('snd.py').read())
song(3.98,13.6,4,1.0,.02,.05);song(16,28.9,16,1.0,.02,.03)
r=np.random.default_rng(6)
def clack(t0,t1,n,g):
    for k in range(n):
        b=t0+(t1-t0)*(k/n);put(s((CL,LH)[int(r.integers(2))],float(r.uniform(-4,5)),0,.07),b,g*float(r.uniform(.5,1)),.12,float(r.uniform(-.6,.6)))
put(s(CL,-6,0,.12),1.05,.5,.3);put(s(CL,-7,0,.12),1.75,.5,.3);put(s(LL,-5,0,.4),3.6,.9,.3)
clack(3.7,10.8,120,.34);clack(16.4,24.6,130,.30)
dive(13.7,.5,3);dive(15.05,.6,-4);boom(16,1);boom(10.9,.8);boom(24.7,.8)
dive(29,.6,-9);put(s(BD(7),-4,0,1.2),28.9,.8,.3);boom(33,1)
finish('m05.wav',((0,4),(13.5,16),(28.8,34)),((16,.2),))
