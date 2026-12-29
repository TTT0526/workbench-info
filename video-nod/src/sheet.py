import cv2,glob,numpy as np,sys
d,c=sys.argv[1],int(sys.argv[2]);R=[]
for f in sorted(glob.glob(d+'/*.jpg')):
    x=cv2.resize(cv2.imread(f),(238,422),interpolation=cv2.INTER_CUBIC);cv2.rectangle(x,(0,402),(56,422),(0,0,0),-1);cv2.putText(x,'%.2f'%(int(f[-8:-4])/13.7815),(3,417),0,.45,(255,255,255),1);R.append(x)
R+=[R[0]*0]*(-len(R)%c);cv2.imwrite(d+'.jpg',np.vstack([np.hstack(R[k:k+c]) for k in range(0,len(R),c)]),[1,90])
