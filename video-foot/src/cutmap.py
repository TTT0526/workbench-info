RM=[(32,36),(110,115),(139,148),(162,164),(192,199),(213,215),(225,228),(240,242),(269,278)]
drop={i for a,b in RM for i in range(a,b+1)};KEEP=[i for i in range(330) if i not in drop];DUR=len(KEEP)/12
def M(t):
    return t-sum(min(max(t-a/12,0),(b+1-a)/12) for a,b in RM)
