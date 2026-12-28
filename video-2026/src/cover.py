import r2d as R,comp as K,cv2,numpy as np
_n=R.numimg;R.numimg=lambda s:_n(s)*0
im=np.clip(R.frame(21.69),0,1)*255
L=K.layer([(440,[('2026 年','serif',120,K.INK)]),(610,[('你真正活了','serif',150,K.INK)]),(1010,[('44','num',430,K.RED),('天','serif',190,K.RED)])])
im=im*(1-L[...,3:]/255)+L[...,:3];cv2.imwrite('cover.png',np.clip(im,0,255).astype('uint8'))
