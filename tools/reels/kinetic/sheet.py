import glob,cv2,numpy as np,sys
f=sorted(glob.glob(sys.argv[1]+'/*.jpg'));W=int(sys.argv[3]) if len(sys.argv)>3 else 8;t=[cv2.resize(cv2.imread(x),(225,400),interpolation=cv2.INTER_AREA) for x in f]
while len(t)%W:t.append(t[0]*0)
cv2.imwrite(sys.argv[2],np.vstack([np.hstack(t[i:i+W]) for i in range(0,len(t),W)]))
