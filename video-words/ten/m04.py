BPM=130;TOT=19.7;MUS='../v11/mu/710.mp3';P0=.419;MBPM=129.9
exec(open('snd.py').read())
song(0,42,160,1.3,.02,.8)
for b in(8,16,24,32):dive(b+.7,.22,-9)
boom(0,.45)
for b in(8,16,24,32):put(s(BD(5),-5,0,1.2),b+1.2,.35,.4)
put(s('susCymb1-bow-2',-7,0,3.2),36,.2,.5)
finish('m04.wav',(),(),.7)
