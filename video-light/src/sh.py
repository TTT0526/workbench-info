import cv2,glob,numpy as np,sys
d,c,o=sys.argv[1],int(sys.argv[2]),sys.argv[3];R=[]
for f in sorted(glob.glob(d+'/*/*.jpg'),key=lambda p:(p[-8:],p)):
    x=cv2.resize(cv2.imread(f),(400,300),interpolation=cv2.INTER_AREA);cv2.rectangle(x,(0,280),(110,300),(0,0,0),-1);cv2.putText(x,f.split('/')[-2]+' %.2f'%(int(f[-8:-4])/13.7815),(3,295),0,.42,(255,255,255),1);R.append(x)
R+=[R[0]*0]*(-len(R)%c);cv2.imwrite(o,np.vstack([np.hstack(R[k:k+c]) for k in range(0,len(R),c)]),[1,90])
