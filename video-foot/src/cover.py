import fin,cv2,numpy as np
x=fin.grade('fr/0016.png',False)[330:1640,190:927];x=cv2.resize(np.clip(x,0,1),(1080,1920),interpolation=cv2.INTER_CUBIC)
T=fin.text(["DON'T","MOVE."],210,230,.98);cv2.imwrite('cover.jpg',np.clip(fin.put(x,T),0,1)*255,[1,94])
