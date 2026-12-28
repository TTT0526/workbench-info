BPM=95;TOT=21.6;MUS='../v8/s3/mu/606.mp3'
import subprocess;o=subprocess.run('python3 beat.py 606:100',shell=True,capture_output=True,text=True).stdout;print(o[:330]);P0=float(o.split('P0 ')[1].split()[0]);MBPM=float(o.split('bpm ')[1].split()[0])
exec(open('snd.py').read())
song(0,33,4,1.2,.05,1.0)
r=np.random.default_rng(3)
for t0,t1,n in((3,6,7),(9,12,9),(15.5,19,10),(24,27,8)):  # drips
    for k in range(n):put(s(LH,float(r.uniform(2,12)),0,.08),t0+(t1-t0)*(k+float(r.uniform(0,.6)))/n,.16,.5,float(r.uniform(-.6,.6)))
for b in(6,12,19):dive(b+.3,.25,-11);put(s(BD(5),-5,0,.8),b+.9,.4,.3)
dive(26.6,.45,-12);dive(27.6,.4,-9);boom(33,.9)
finish('m10.wav',(),())
