# LIGHT - the score, shared by the music renderer and by every picture scene (so each picture event is a real note). 128 BPM, 16 bars, D minor.
BPM=128.;TR=2;KP=[0,3,6,8,12]
def _k():
    K=[]
    for bar in range(15):
        o=bar*4
        if bar==0:K+=[(o+q,1.) for q in(0,1,2)]
        elif bar==8:K+=[(o,1.1)]
        else:K+=[(o+st*.25,1. if st in(0,8,12) else .9) for st in KP]
    return K+[(60,1.15)]
KICK=_k();KB=[b for b,_ in KICK]
DON=[(16,1.),(17,.9),(17.5,.8),(18,1.),(19,.95),(19.5,.85)];KA=[(18.75,.7),(19.75,.6)]                # big drum (Japan)
TOM=[(20,1.,0),(20.75,.9,1),(21.5,.8,2),(22,1.,0),(22.5,.9,1),(22.75,.8,2),(23.25,.8,1),(23.5,.9,2),(23.75,1.,0)];CYM=[21,23]   # drum + cymbals (China)
TAB=[(0,('ghe1','na')),(2,('te1',)),(3,('tun1',)),(4,('na',)),(6,('ghe2','te2')),(7,('ke1',)),(8,('ghe3','na_o')),(9,('te1',)),(11,('re',)),(12,('tun2','ghe1')),(14,('dhec',)),(15,('na_s',))]
TABLA=[(24+st*.25,n) for st,n in TAB]
DJ=[(28+st*.25,k) for st,k in zip(range(16),'B.TS.B.ST.SB.TSS') if k!='.']                          # hand drum: Bass Tone Slap (France)
GONG=[32,60];FILL=[(34+i*.25,.3+.3*i/4) for i in range(4)]+[(35+i*.125,.6+.4*i/8) for i in range(8)]
T=lambda ps:[p+TR for p in ps]
PA=[(0,[48,60,63,67]),(3,[70,75]),(6,[67,72]),(8,[60,63,67]),(11,[72,75]),(14,[46,58,65,70,74])]
PB=[(0,[44,56,63,68]),(3,[72,75]),(6,[68,72]),(8,[56,60,63]),(10,[75]),(12,[77]),(13,[75]),(14,[43,55,62,67,71])]
PT=[(st,[48,60,63,67,70,72]) for st in(0,3,6,8)]+[(12,[55,67,71,74,79])]
PIANO=[]
for bar in range(9,15):
    for st,ps in (PT if bar==14 else PA if bar%2==1 else PB):PIANO+=[(bar*4+st*.25,.22 if len(ps)<3 else .3,p,104 if st%4==0 else 92) for p in T(ps)]
PIANO+=[(60,3.,p,118) for p in T([36,48,60,63,67,72])]
VSP=[];VLN=[]
for bar in(11,12):
    for i,st in enumerate((0,2,3,6,8,10,11,14)):VSP.append((bar*4+st*.25,.2,[75,79,82,79,84,82,79,87][i]+TR,96 if st%2==0 else 84))
VLN+=[(44,2.,79+TR,96),(46,1.,82+TR,100),(47,1.,84+TR,104),(48,3.,87+TR,108),(51,1.,86+TR,100),(52,2.,91+TR,112),(54,2.,89+TR,108),(56,1.5,87+TR,108),(57.5,2.5,91+TR,112)]
VSP+=[(56+st*.25,.2,p+TR,110) for st,p in((0,84),(3,84),(6,87),(8,84),(12,83))];VLN+=[(60,3.,96+TR,116),(60,3.,84+TR,110)]
BR=[]
for bar in(13,14):
    o=bar*4;BR+=[(o+st*.25,.2 if st<12 else .5,T([48,55,63,67,70,75] if st<8 else [44,56,63,68,72,75] if st==8 else [43,55,62,67,71,79]),122 if st in(0,8,12) else 108) for st in KP]
BR+=[(60,2.6,T([36,48,55,63,67,72,79]),127)]
