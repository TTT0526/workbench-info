BPM=100;TOT=21.4;MUS='../v11/mu/1033.mp3';P0=.539;MBPM=110
exec(open('snd.py').read())
import pickle
hits=pickle.load(open('pile.pkl','rb'))[2]
r=np.random.default_rng(4);last=-1
for t,p in sorted(hits):                               # every real collision makes a sound, louder when it hits harder
    if t>24.4 or t-last<.10:continue
    last=t;g=min(1,p/40);put(s(BD(5),float(r.uniform(-3,4)),0,.35),t,.25+.6*g,.12,float(r.uniform(-.4,.4)));put(s((CL,LL)[int(r.integers(2))],float(r.uniform(-9,-3)),0,.09),t,.25+.35*g,.1,float(r.uniform(-.5,.5)))
boom(20.5,1.1);put(s(TI,0,0,.4),22,.35,.2);put(s(TI,0,0,.4),23,.35,.2)
put(s('Ratchet1-Fast',-6,0,.4),24.2,.5,.2);dive(24.5,.8,-8);dive(27.2,.6,-9)
put(s('susCymb1-bow-2',-5,0,3.5),28,.22,.6);put(s(TI,5,0,2),28.2,.2,.6);put(s(TI,5,0,2),31.7,.14,.6)
finish('m09.wav',((0,36),),())
