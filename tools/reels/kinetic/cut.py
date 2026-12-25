import cv2,numpy as np
A='/home/claude/tmm/web/assets/'
def cut(src,name,W,crop=None,thr=16,keep=0.01,half=True,add=None):
    im=cv2.imread(A+src,cv2.IMREAD_COLOR)
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
    if crop:x0,y0,x1,y1=crop;g=g[y0:y1,x0:x1]
    s=W/g.shape[1];g=cv2.resize(g,None,fx=s,fy=s,interpolation=cv2.INTER_LANCZOS4)
    b=cv2.GaussianBlur(g,(0,0),2.2*max(1,s*.7));m=(b>thr).astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25)))
    n,l,st,_=cv2.connectedComponentsWithStats(m)
    for i in range(1,n):
        if st[i,4]<keep*m.size:m[l==i]=0
    if add:
        cv2.ellipse(m,add[0],add[1],0,0,360,1,-1);cv2.rectangle(m,(330,1290),(760,1533),1,-1)
    inv=1-m;n,l,st,_=cv2.connectedComponentsWithStats(inv)   # fill small holes
    for i in range(1,n):
        if st[i,4]<0.012*m.size:m[l==i]=1
    m=cv2.erode(m,np.ones((3,3),np.uint8),iterations=2)
    a=cv2.GaussianBlur(m*255,(0,0),1.3)
    f=g.astype(np.float32)/255;f=np.clip((f-.03)*1.25,0,1)**.8
    f+=.35*(f-cv2.GaussianBlur(f,(0,0),3));f=np.clip(f,0,1)
    if half:
        h,w=f.shape;y,x=np.mgrid[0:h,0:w];p=8.;u=(x+y)/p*np.pi/1.414;v=(x-y)/p*np.pi/1.414
        sc=(np.cos(u)*np.cos(v)+1)/2; dot=np.clip((cv2.GaussianBlur(f,(0,0),2)-sc*.92)*5+.5,0,1)
        f=f*.62+dot*.38
    o=(f*255).astype(np.uint8);cv2.imwrite(f'cut/{name}.png',cv2.merge([o,o,o,a]))
cut('art/mind.webp','mind',1150,add=((455,320),(175,215)))
cut('art/stoic.webp','stoic',1000)
cut('art/faith.webp','faith',1000)
cut('art/body.webp','body',1000)
cut('art/column.webp','column',1000)
cut('art/laurel.webp','laurel',1000)
cut('art2/busts.webp','b1',620,(0,0,520,864),24)
cut('art2/busts.webp','b2',620,(480,0,1050,864),24)
cut('art2/busts.webp','b3',620,(1030,0,1536,864),24)
cut('art/lessons/the-repair.webp','vase',1500,None,14)
cut('art/lessons/first-principles.webp','fp',1500,None,14)
cut('art/lessons/posture-check.webp','post',1500,None,14)
import glob
S=np.full((1240,1800,3),(60,60,120),np.uint8)
for i,f in enumerate(sorted(glob.glob('cut/*.png'))):
    im=cv2.imread(f,-1);s=min(290/im.shape[1],400/im.shape[0]);im=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);y,x=i//6*410,i%6*300;h,w=im.shape[:2];a=im[...,3:]/255.
    S[y:y+h,x:x+w]=S[y:y+h,x:x+w]*(1-a)+im[...,:3]*a;cv2.putText(S,f[4:],(x+5,y+400),0,.6,(255,255,255),1)
cv2.imwrite('/tmp/cuts.jpg',S)
