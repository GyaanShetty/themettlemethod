import cv2,sys,numpy as np
f,step,a,b,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),sys.argv[5]
c=cv2.VideoCapture(f);O=[];t=a
while t<b:
    c.set(0,t*1000);k,i=c.read()
    if not k:break
    i=cv2.resize(i,(160,120));cv2.putText(i,f'{t:.0f}',(3,14),0,.45,(0,255,255),1);O.append(i);t+=step
while len(O)%12:O.append(O[0]*0)
cv2.imwrite(out,np.vstack([np.hstack(O[i:i+12]) for i in range(0,len(O),12)]))
