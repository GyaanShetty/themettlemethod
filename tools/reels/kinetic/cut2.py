import re,cv2,numpy as np
s=open('../k1/cut.py').read();exec(s[:s.index("cut('art/mind.webp'")])
cut('art/lessons/strength-basics.webp','sphere',1500,(330,60,1536,1024),18)
cut('art/bond.webp','bond',1300)
from rembg import remove,new_session
im=cv2.imread('jf/t_553.5.png');P=np.array([(158,52),(180,45),(202,52),(210,70),(209,95),(206,112),(215,120),(245,132),(262,148),(275,180),(285,216),(240,218),(190,215),(116,210),(124,180),(140,150),(165,132),(170,118),(157,100),(150,75)],np.float32)*1.6
Z=5;big=cv2.resize(im,None,fx=Z,fy=Z,interpolation=cv2.INTER_LANCZOS4);m=np.zeros(big.shape[:2],np.uint8);cv2.fillPoly(m,[(P*Z).astype(np.int32)],255)
c=im[20:330,215:505];h=remove(cv2.resize(c,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC),session=new_session('u2net_human_seg'),only_mask=True);H=np.zeros(im.shape[:2],np.uint8);H[20:330,215:505]=cv2.resize(h,(290,310));H=cv2.resize(H,(m.shape[1],m.shape[0]))
top=int(118*1.6*Z);m[:top]=np.minimum(m[:top],(H[:top]>110)*255)
m=(cv2.GaussianBlur(m,(0,0),7)>128).astype(np.uint8)*255;a=cv2.GaussianBlur(m,(0,0),2)
g=cv2.cvtColor(big,cv2.COLOR_BGR2GRAY).astype(np.float32)/255;g=cv2.GaussianBlur(g,(0,0),1.5);g=np.clip((g-.02)*1.35,0,1)**.72;g=np.clip(g+.6*(g-cv2.GaussianBlur(g,(0,0),6)),0,1)
y,x=np.mgrid[0:g.shape[0],0:g.shape[1]];u=(x+y)/9*np.pi/1.414;v=(x-y)/9*np.pi/1.414;sc=(np.cos(u)*np.cos(v)+1)/2;g=g*.6+np.clip((cv2.GaussianBlur(g,(0,0),2)-sc*.92)*5+.5,0,1)*.4
x0,y0,w,hh=cv2.boundingRect(m);o=(g*255).astype(np.uint8);cv2.imwrite('cut/jfk.png',cv2.merge([o,o,o,a])[y0:y0+hh,x0:x0+w]);print(w,hh)
