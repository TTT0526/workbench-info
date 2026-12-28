BPM=100;TOT=21.9;MUS='../v11/mu/595.mp3';P0=.0;MBPM=99.9
import subprocess;o=subprocess.run('python3 beat.py 595:100',shell=True,capture_output=True,text=True).stdout;print(o[:240]);P0=float(o.split('P0 ')[1].split()[0]);MBPM=float(o.split('bpm ')[1].split()[0])
exec(open('snd.py').read())
song(0,36,0,1.0,.05,.5)
r=np.random.default_rng(2)
def steps(t0,t1,n,g):
    for k in range(n):put(s(('ConL','509714')[0] if False else CL,float(r.uniform(-14,-5)),0,.05),t0+(t1-t0)*float(r.uniform(0,1)),g*float(r.uniform(.4,1)),.2,float(r.uniform(-.8,.8)))
for t in(4,9,13,18):steps(t-.9,t+.7,60,.12);dive(t+.1,.28,-7);put(s(BD(5),-3),t+.6,.5,.2)
steps(23.4,27,70,.10);dive(25,.3,-9)
put(s(TI,2,0,1.0),31,.25,.5)
finish('m06.wav',(),())
