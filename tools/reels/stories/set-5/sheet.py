import cv2,glob,os,numpy as np
from concurrent.futures import ThreadPoolExecutor
F=sorted(glob.glob('mx/*.mp4'))
def f1(f):
    c=cv2.VideoCapture(f);n=int(c.get(7));fps=c.get(5) or 30;o=[]
    for p in(.2,.7):
        c.set(1,int(n*p));k,i=c.read()
        if not k:i=np.zeros((90,160,3),np.uint8)
        h,w=i.shape[:2]
        if h>w: i=i[:, :]
        i=cv2.resize(i,(int(w*96/h),96),interpolation=cv2.INTER_AREA);i=i[:, :172] if i.shape[1]>172 else cv2.copyMakeBorder(i,0,0,0,172-i.shape[1],cv2.BORDER_CONSTANT)
        o.append(i[:, 40:132] if w>h and 0 else i[:, :86] if h>w else cv2.resize(i,(86,48)) if 0 else i[:, 43:129])
    z=np.hstack(o);z=cv2.copyMakeBorder(z,0,16,0,4,cv2.BORDER_CONSTANT);cv2.putText(z,os.path.basename(f)[:-4]+f' {n/fps:.0f}',(1,108),0,.36,(255,255,255),1);return z
with ThreadPoolExecutor(2) as x:O=list(x.map(f1,F))
print(len(O))
C=11
for s in range(0,len(O),C*14):
    o=O[s:s+C*14]
    while len(o)%C:o.append(o[0]*0)
    cv2.imwrite(f't/mx{s//(C*14)}.jpg',np.vstack([np.hstack(o[i:i+C]) for i in range(0,len(o),C)]))
