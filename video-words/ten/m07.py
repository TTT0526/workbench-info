BPM=120;TOT=16.9;MUS='../v7/mus/t/1140.mp3';P0=.239;MBPM=120
exec(open('snd.py').read())
import importlib.util
sys_=__import__('sys');sys_.argv=['x'];sp=importlib.util.spec_from_file_location('f07','f07.py');f=importlib.util.module_from_spec(sp);sp.loader.exec_module(f)
song(0,32.9,8,.95,.05,.02)
PENT=[0,2,4,7,9,12,14,16,19,21,24]
for k in f.KEY:
    i=round(k[1]/1.06+4);n=PENT[max(0,min(10,i))];put(s(LH,n-9,0,.35),k[4],.75,.25,k[1]*.12);put(s(BD(4),n*.3,0,.15),k[4],.30,.1)
for a,b in zip(f.ST[1:],[k for k in range(9)]):dive(a-.05,.30,2)
dive(26.2,.5,-5);boom(27,.7)
for q in range(4):
    for n in range(4):put(s(LH,PENT[n*2]-9+q,0,.3),28+q+n*.12,.35,.3,(-.5,-.2,.2,.5)[n])
boom(33,1.1)
finish('m07.wav',(),((27,.2),))
