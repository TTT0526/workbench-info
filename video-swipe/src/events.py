# one timeline shared by music and picture. beats @112.5 BPM, 60 fps -> 32 frames per beat
BPM=112.5;BEATS=48;FPB=32;SW=.045
def sw(b):   # swing: only the weak 16ths are late
    k=round(b*4);return b+SW if abs(b*4-k)<.01 and k%2 else b
L,C,Rr=230,540,850;T,M,B=620,1000,1330
# finger arrivals: beat, x, y, plate that is pulled in, move, note(semitones above F4)
SWIPE=[(4,Rr,M,'flute','R',0),(5,L,M,'silk','L',7),(6,Rr,M,'pins','R',3),(7,L,M,'merc','L',10),
 (8,Rr,M,'gem','R',12),(8.75,L,M,'tunnel','L',7),(9.5,Rr,M,'fibre','R',10),(10.5,C,T,'twist','U',3),(11.25,C,B,'silk','D',0)]
TAPS=[20,20.75,21.5,22.5,23.25,23.5]                     # strips
DIAG=[(24,Rr,B,'gem'),(25,L,T,'knot'),(25.75,Rr,T,'merc'),(26.5,L,B,'pins'),(27.5,C,M,'fibre')]
CELLS=[(28,0,0),(28.5,1,0),(29,2,0),(29.5,2,1),(29.75,1,1),(30,0,1),(30.5,0,2),(31,1,2),(31.5,2,2)]
TURN=[32,32.75,33.5,34,34.75,35.5]
WHIP=[(36,Rr,M,'silk','R'),(36.5,L,M,'flute','L'),(37,Rr,M,'gem','R'),(37.5,L,M,'pins','L'),(38,Rr,M,'merc','R'),(38.5,L,M,'tunnel','L'),(39,C,M,'knot','R')]
ZOOM=[40,41,42,42.75,43.25,43.5,43.75]
