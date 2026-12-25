import cv2,numpy as np,glob,os
os.makedirs('v/obama',exist_ok=True);F=sorted(glob.glob('ob/*.png'));n=len(F);W,H=1200,int(262*1200/330)
def mk(i):
    p=f'obm/{os.path.basename(F[i])}';return cv2.imread(p,0).astype(np.float32) if os.path.exists(p) else None
y,x=np.mgrid[0:H,0:W];u=(x+y)/9*np.pi/1.414;v=(x-y)/9*np.pi/1.414;sc=(np.cos(u)*np.cos(v)+1)/2
prev=None
for i in range(n):
    m=mk(i)
    if m is None:
        a=mk(i-1);b=mk(i+1) if i+1<n else None;m=a if b is None else (a+b)/2
    m=m[:524];g=cv2.cvtColor(cv2.imread(F[i]),cv2.COLOR_BGR2GRAY)[:262].astype(np.float32)/255
    g=cv2.resize(g,(W,H),interpolation=cv2.INTER_CUBIC);g=np.clip((g-.03)*1.4,0,1)**.8;g=np.clip(g+.6*(g-cv2.GaussianBlur(g,(0,0),5)),0,1)
    g=g*.66+np.clip((cv2.GaussianBlur(g,(0,0),2)-sc*.92)*5+.5,0,1)*.34
    m=cv2.resize(m,(W,H),interpolation=cv2.INTER_CUBIC);m=np.clip((cv2.GaussianBlur(m,(0,0),3)-110)/60,0,1)*255
    b=(m>90).astype(np.uint8);k,l,st,_=cv2.connectedComponentsWithStats(b)
    if k>2:
        q=1+int(np.argmax(st[1:,4]));m=m*cv2.GaussianBlur(cv2.dilate((l==q).astype(np.float32),np.ones((9,9))),(0,0),2)
    m[:int(H*.62),int(W*.86):]=0
    o=(np.clip(g,0,1)*255).astype(np.uint8);cv2.imwrite(f'v/obama/{i+1:03d}.png',cv2.merge([o,o,o,m.astype(np.uint8)]),[cv2.IMWRITE_PNG_COMPRESSION,1])
print(n)
